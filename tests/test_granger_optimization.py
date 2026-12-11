import json
import runpy
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import pytest

PACK = Path(__file__).resolve().parents[1] / "Granger-Skills"


def test_v11_contains_exact_v10_skill_identities_and_fits_three_at_once():
    pack = runpy.run_path(str(PACK / "pack.py"))
    rows = pack["validate"]()
    audit = {
        entry["id"]: entry
        for entry in json.loads((PACK / "evaluation/skills-audit.json").read_text("utf-8"))
    }
    with ZipFile(PACK / "evaluation/skills-v1.0.zip") as previous:
        skills = {path.relative_to(PACK).as_posix() for path, _, _ in rows}
        assert skills == {name for name in previous.namelist() if name.startswith("skills/")}
        assert audit.keys() == {meta["name"] for _, meta, _ in rows}
        for path, meta, text in rows:
            old = previous.read(path.relative_to(PACK).as_posix()).replace(b"\r\n", b"\n")
            new = path.read_bytes().replace(b"\r\n", b"\n")
            entry = audit[meta["name"]]
            assert sha256(old).hexdigest() == entry["sha256_v1.0"]
            assert sha256(new).hexdigest() == entry["sha256_v1.1"]
            assert len(text) == entry["after"]
    assert {meta["version"] for _, meta, _ in rows} == {"1.1.0"}
    largest = sorted((len(body.replace("\n", "\r\n")) for _, _, body in rows), reverse=True)[:3]
    assert sum(largest) <= 9500


def test_calculator_preserves_exact_values_and_rejects_float_amounts():
    calculate = runpy.run_path(str(PACK / "calculations.py"))["calculate"]
    left, right = "900719925474099300007", "900719925474099300024"
    assert calculate("integer_difference", json.dumps({"left": left, "right": right})) == {
        "right_minus_left": "17",
        "equal": False,
    }
    assert calculate("decimal_difference", '{"left":"82","right":"86.8"}') == {
        "right_minus_left": "4.8",
        "equal": False,
    }
    with pytest.raises(ValueError, match="decimal strings"):
        calculate("integer_difference", '{"left":900719925474099300007,"right":"1"}')
    assert calculate(
        "integer_bounds", '{"observed":"13","intervals":[{"low":"1","high":"10"}]}'
    ) == {
        "minimum": "14",
        "maximum": "23",
    }


def test_calculator_enforces_time_layer_direction_and_observation_status():
    calculate = runpy.run_path(str(PACK / "calculations.py"))["calculate"]
    facts = [
        ("F1", "R", "S", "14", "flow", "observed"),
        ("F2", "S", "T", "12", "flow", "observed"),
        ("F3", "T", "R", "16", "flow", "observed"),
        ("F4", "S", "U", "15", "flow", "observed"),
        ("F5", "U", "R", "18", "flow", "observed"),
        ("F6", "S", "R", "20", "flow", "computed"),
        ("F7", "S", "R", "20", "other", "observed"),
        ("F8", "S", "R", "14", "flow", "observed"),
    ]
    edges = [
        dict(zip(("id", "from", "to", "time", "layer", "status"), fact, strict=True))
        for fact in facts
    ]
    result = calculate(
        "temporal_paths", json.dumps({"start": "R", "target": "R", "layer": "flow", "edges": edges})
    )
    assert result == {
        "paths": [{"nodes": ["R", "S", "U", "R"], "ids": ["F1", "F4", "F5"]}],
        "ignored_edges": ["F6", "F7"],
        "truncated": False,
    }


def test_calculator_keeps_namespaces_and_checks_evidence_ids():
    calculate = runpy.run_path(str(PACK / "calculations.py"))["calculate"]
    data = {
        "rows": [
            {"id": "a", "namespace": "A", "key": "7", "version": "1"},
            {"id": "b", "namespace": "A", "key": "7", "version": "1"},
            {"id": "c", "namespace": "B", "key": "7", "version": "1"},
            {"id": "d", "namespace": "A", "key": "7", "version": "2"},
        ]
    }
    assert calculate("duplicates", json.dumps(data)) == {
        "groups": 3,
        "repeated_keys": [{"key": ["A", "7", "1"], "ids": ["a", "b"]}],
    }
    assert calculate("evidence_ids", '{"known":["a","b"],"requested":["a","a","c"]}') == {
        "known": ["a"],
        "unknown": ["c"],
        "repeated": ["a"],
    }
    assert calculate("robust_summary", '{"values":["3","5","100"]}') == {
        "n": 3,
        "median": "5",
        "mad": "2",
    }
