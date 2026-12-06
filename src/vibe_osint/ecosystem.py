from __future__ import annotations

from pathlib import Path
from typing import Literal

import yaml

from .catalog import data_root, providers, skills
from .evidence import Model

CatalogKind = Literal["skills", "providers", "tools", "mcp-servers", "frameworks"]
CATALOG_KINDS = ("skills", "providers", "tools", "mcp-servers", "frameworks")


class CatalogPage(Model):
    kind: CatalogKind
    entries: list[dict]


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


def export_skills(destination: Path, selected: str | None = None) -> int:
    root = data_root()
    entries = [item for item in skills() if selected is None or item.id == selected]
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
                "compatibility": "Vibe-OSINT CLI or MCP and the providers listed in the workflow",
                "metadata": {
                    "category": item.category,
                    "providers": ", ".join(item.providers),
                    "risk-level": item.risk_level,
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
        if not path.exists():
            path.write_text(content, encoding="utf-8")
    return len(documents)
