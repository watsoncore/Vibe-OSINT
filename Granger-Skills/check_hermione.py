"""Verify the pack through the installed Hermione SkillsManager in scratch vaults."""

from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory

from grangerpet.agent_tools import _SPECS
from grangerpet.geoint.browser_controller import tool_specs
from grangerpet.hermione_extensions import skill_context
from grangerpet.hermione_skills import SkillsManager, _github_target

ROOT = Path(__file__).resolve().parent


def main():
    files = sorted((ROOT / "skills").glob("*/*/SKILL.md"))
    known = {spec.name for spec in _SPECS}
    catalog = []
    with TemporaryDirectory(prefix="granger-skills-test-") as directory:
        for index in range(0, len(files), 48):
            manager = SkillsManager(Path(directory) / str(index))
            for path in files[index : index + 48]:
                item = manager.import_local(path.parent)
                assert not item["enabled"], path
                assert not set(item["tools"]) - known, (path, item["tools"])
                assert item["triggers"], path
                assert manager.select(item["name"]) == [], path
                identifier = item["id"]
                manager.set_enabled(identifier, True)
                imported = manager.read(identifier)
                picked = [
                    row for row in manager.select(item["triggers"][0]) if row["id"] == identifier
                ]
                assert picked and picked[0]["instructions"] == imported["instructions"], path
                assert manager.select(item["name"])[0]["id"] == identifier, path
                assert not manager.select("Привет!"), path
                assert manager.import_local(path)["id"] == identifier, path
                assert manager.read(identifier)["enabled"], path
                manager.set_enabled(identifier, False)
                catalog.append((manager, identifier, imported))
                remote = (
                    "https://github.com/watsoncore/Vibe-OSINT/tree/main/"
                    + path.parent.relative_to(ROOT.parent).as_posix()
                )
                assert _github_target(remote)[1].endswith(f"{path.parent.name}/SKILL.md")
            assert len(manager.list()) == len(files[index : index + 48])
        manager = catalog[0][0]
        names = []
        for mgr, identifier, record in catalog[:4]:
            mgr.set_enabled(identifier, True)
            names.append(record["name"])
        picked = manager.select(" ".join(names))
        assert len(picked) == 3
        context = skill_context(picked)
        assert sum(len(row["instructions"]) for row in context) <= 9500
        assert all(len(row["instructions"]) <= 5000 for row in context)
    actions = {row["action"] for row in tool_specs()}
    assert {
        "map_observe",
        "panorama_view",
        "street_open",
        "street_rotate",
        "street_set_fov",
        "street_move",
        "street_observe",
        "street_get_metadata",
    } <= actions
    print(
        json.dumps(
            {
                "imports": len(catalog),
                "vaults": 2,
                "tools": sorted({tool for _, _, record in catalog for tool in record["tools"]}),
                "max_selected": 3,
                "context_characters": sum(len(row["instructions"]) for row in context),
                "largest_skill": max(len(item["instructions"]) for _, _, item in catalog),
            }
        )
    )


if __name__ == "__main__":
    main()
