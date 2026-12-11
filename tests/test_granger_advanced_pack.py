import runpy
from pathlib import Path

import pytest
import yaml

PACK = Path(__file__).resolve().parents[1] / "Granger-Skills"


def test_advanced_skills_validate_and_do_not_overlap_the_repository_catalog():
    tools = runpy.run_path(str(PACK / "pack.py"))
    rows = tools["validate"]()
    assert len(rows) == 61
    catalog = yaml.safe_load((PACK / "catalog.yaml").read_text("utf-8"))
    assert catalog == tools["catalog_entries"](rows)
    existing = yaml.safe_load((PACK.parent / "skills" / "catalog.yaml").read_text("utf-8"))
    assert not {meta["name"] for _, meta, _ in rows}.intersection(row["id"] for row in existing)
    for path in (PACK / "Hard-Prompts").glob("*.md"):
        if path.name != "README.md":
            assert "## Вход" in path.read_text("utf-8")
    assert len(list((PACK / "Hard-Prompts").glob("*.md"))) == 13


def test_portable_installer_rejects_conflict_without_partial_installation(tmp_path):
    tools = runpy.run_path(str(PACK / "pack.py"))
    rows = tools["validate"]()[:2]
    base = tmp_path / ".agents" / "skills"
    conflict = base / rows[1][1]["name"] / "SKILL.md"
    conflict.parent.mkdir(parents=True)
    conflict.write_text("Existing skill", encoding="utf-8")
    with pytest.raises(ValueError, match="Different content"):
        tools["install"](rows, "codex", tmp_path)
    assert not (base / rows[0][1]["name"]).exists()
    assert conflict.read_text("utf-8") == "Existing skill"


def test_benchmark_rejects_a_large_integer_ending_in_the_expected_digit():
    tools = runpy.run_path(str(PACK / "evaluation" / "run.py"))
    sample = next(row for row in tools["load_cases"]() if row["id"] == "balance-precision")
    record = {
        "claim": "The difference = 3000000000000000803 wei.",
        "ids": ["B1", "B2"],
        "check": "subtract the integers",
        "alternative": "clock mismatch",
        "status": "observed",
    }
    wrong = tools["score"](sample, [record])
    right = tools["score"](sample, [{**record, "claim": "The difference is exactly 3 wei."}])
    assert (wrong["confirmed"], wrong["false"]) == (0, 1)
    assert (right["confirmed"], right["false"]) == (1, 0)
