from __future__ import annotations

import os
from pathlib import Path
from typing import Literal

import yaml

from .catalog import SkillImplementation, data_root, providers, skills
from .evidence import Model

CatalogKind = Literal["skills", "providers", "tools", "mcp-servers", "frameworks"]
CATALOG_KINDS = ("skills", "providers", "tools", "mcp-servers", "frameworks")


class CatalogPage(Model):
    kind: CatalogKind
    entries: list[dict]
    total: int | None = None
    next_offset: int | None = None


def discover(kind: CatalogKind) -> CatalogPage:
    if kind == "skills":
        rows = [item.model_dump(mode="json") for item in skills()]
    elif kind == "providers":
        rows = [item.model_dump(mode="json") for item in providers()]
    else:
        rows = yaml.safe_load(
            (data_root() / "catalogs" / f"{kind}.yaml").read_text(encoding="utf-8"),
        )
    return CatalogPage(kind=kind, entries=rows)


def export_skills(
    destination: Path,
    selected: str | None = None,
    implementation: SkillImplementation | None = None,
) -> int:
    root = data_root()
    entries = [
        item
        for item in skills()
        if (selected is None or item.id == selected)
        and (implementation is None or item.implementation == implementation)
    ]
    if not entries:
        raise ValueError("Unknown skill")
    documents = {}
    for item in entries:
        source = (root / item.workflow_file).read_text(encoding="utf-8")
        _, separator, body = source.removeprefix("---\n").partition("\n---\n")
        if not separator:
            raise ValueError(f"{item.id}: malformed skill header")
        front = yaml.safe_dump(
            {
                "name": item.id,
                "description": item.description,
                "license": "MIT",
                "compatibility": (
                    "Vibe-OSINT CLI or MCP and the providers listed in the workflow"
                    if item.implementation == "executable"
                    else "Access to the sources and tools listed in the workflow"
                ),
                "metadata": {
                    "category": item.category,
                    "providers": ", ".join(item.providers),
                    "tools": ", ".join(item.tools),
                    "risk-level": item.risk_level,
                    "implementation": item.implementation,
                },
            },
            allow_unicode=True,
            sort_keys=False,
        )
        path = destination / item.id / "SKILL.md"
        content = f"---\n{front}---\n{body}"
        if path.exists() and path.read_text(encoding="utf-8") != content:
            raise ValueError(f"Different content already exists at {path}")
        documents[path] = content
    for path, content in documents.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("x", encoding="utf-8") as file:
                file.write(content)
        except FileExistsError:
            if path.read_text(encoding="utf-8") != content:
                raise ValueError(f"Different content already exists at {path}") from None
    return len(documents)


def skill_destination(host: str, workspace: Path | None = None) -> Path:
    if host == "hermes":
        default = Path.home() / ".hermes"
        if os.name == "nt" and os.getenv("LOCALAPPDATA"):
            default = Path(os.environ["LOCALAPPDATA"]) / "hermes"
        profile = workspace or (
            Path(os.environ["HERMES_HOME"]) if os.getenv("HERMES_HOME") else default
        )
        return profile / "skills"
    directory = {"codex": ".agents", "claude-code": ".claude"}[host]
    return (workspace or Path.cwd()) / directory / "skills"
