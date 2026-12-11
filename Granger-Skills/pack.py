"""Validate, locate and install the separate Granger Agent Skills pack."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

import yaml

from vibe_osint.catalog import MethodInput, MethodResult
from vibe_osint.ecosystem import skill_destination

ROOT = Path(__file__).resolve().parent
LIMITS = {"socmint": 12, "geoint": 11, "blockchain": 13, "graph": 11, "data": 14}
CORE_SECTIONS = ("Вход", "Проверка", "Вычисления и источники", "Вывод")


def read_skill(path: Path) -> tuple[dict, str]:
    text = path.read_text("utf-8")
    if len(text.encode("utf-8")) > 24 * 1024:
        raise ValueError(f"{path}: file exceeds the Hermione size limit")
    header, separator, body = text.removeprefix("---\n").partition("\n---\n")
    if not text.startswith("---\n") or not separator:
        raise ValueError(f"{path}: invalid frontmatter")
    metadata = yaml.safe_load(header)
    if not isinstance(metadata, dict):
        raise TypeError(f"{path}: frontmatter must be a mapping")
    return metadata, body.strip()


def validate() -> list[tuple[Path, dict, str]]:
    rows = []
    names, triggers, methods = set(), set(), set()
    for path in sorted((ROOT / "skills").glob("*/*/SKILL.md")):
        meta, body = read_skill(path)
        name = meta["name"]
        trigger = meta["metadata"]["triggers"]
        category = path.parent.parent.name
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or len(name) > 64:
            raise ValueError(f"{path}: invalid Agent Skills name")
        if not 1 <= len(meta["description"]) <= 1024 or not 1 <= len(trigger) <= 200:
            raise ValueError(f"{path}: invalid description or trigger")
        if name != path.parent.name or len(body) > 5000 or name in names or trigger in triggers:
            raise ValueError(f"{path}: duplicate identity or Hermione context limit exceeded")
        if (
            meta["category"] != category
            or meta["implementation"] != "methodological"
            or meta["inputs"] != list(MethodInput.model_fields)
            or meta["outputs"] != list(MethodResult.model_fields)
            or not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", meta["version"])
        ):
            raise ValueError(f"{path}: invalid Vibe-OSINT metadata or schema mapping")
        if meta.get("allowed-tools", "").split() != meta["requires"]["tools"]:
            raise ValueError(f"{path}: inconsistent tool metadata")
        sections = dict(
            re.findall(r"^## (.+?)\s*\n(.*?)(?=\n## |\Z)", body, re.DOTALL | re.MULTILINE)
        )
        if tuple(sections) != CORE_SECTIONS or any(
            len(text.strip()) < 22 for text in sections.values()
        ):
            raise ValueError(f"{path}: missing, extra or empty section")
        method = sections["Проверка"].strip().casefold()
        if method in methods:
            raise ValueError(f"{path}: duplicate operative method")
        names.add(name)
        triggers.add(trigger)
        methods.add(method)
        rows.append((path, meta, body))
    if Counter(row["category"] for _, row, _ in rows) != LIMITS:
        raise ValueError("Skill coverage differs from the requested set")
    return rows


def portable(meta: dict, body: str) -> str:
    fields = {
        "name": meta["name"],
        "description": meta["description"],
        "license": "MIT",
        "metadata": {
            **meta["metadata"],
            "version": meta["version"],
            "category": meta["category"],
            "tools": ", ".join(meta["requires"]["tools"]),
        },
    }
    return (
        "---\n"
        + yaml.safe_dump(fields, allow_unicode=True, sort_keys=False)
        + "---\n\n"
        + body
        + "\n"
    )


def install(rows: list[tuple[Path, dict, str]], host: str, workspace: Path | None) -> Path:
    destination = skill_destination(host, workspace)
    files = {
        destination / meta["name"] / "SKILL.md": portable(meta, body) for _, meta, body in rows
    }
    for path, content in files.items():
        if path.exists() and path.read_text("utf-8") != content:
            raise ValueError(f"Different content already exists at {path}")
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            with path.open("x", encoding="utf-8", newline="\n") as stream:
                stream.write(content)
        except FileExistsError:
            if path.read_text("utf-8") != content:
                raise ValueError(f"Different content already exists at {path}") from None
    return destination


def catalog_entries(rows: list[tuple[Path, dict, str]]) -> list[dict]:
    return [
        {
            "id": meta["name"],
            "version": meta["version"],
            "category": meta["category"],
            "title": meta["metadata"]["title"],
            "description": meta["description"],
            "path": path.relative_to(ROOT).as_posix(),
        }
        for path, meta, _ in rows
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("validate")
    catalog = commands.add_parser("catalog")
    catalog.add_argument("--format", choices=("markdown", "yaml"), default="markdown")
    installer = commands.add_parser("install")
    installer.add_argument("host", choices=("codex", "claude-code", "hermes"))
    installer.add_argument("--workspace", type=Path)
    group = installer.add_mutually_exclusive_group()
    group.add_argument("--category", choices=LIMITS)
    group.add_argument("--skill")
    args = parser.parse_args()
    rows = validate()
    if args.command == "validate":
        print(
            f"{len(rows)} skills; max Hermione body = {max(len(body) for _, _, body in rows)} characters"
        )
    elif args.command == "catalog":
        entries = catalog_entries(rows)
        if args.format == "yaml":
            print(yaml.safe_dump(entries, allow_unicode=True, sort_keys=False), end="")
        else:
            for category in LIMITS:
                print("\n### " + category.upper() + "\n")
                for entry in (entry for entry in entries if entry["category"] == category):
                    print(f"- [{entry['title']}]({entry['path']}). {entry['description']}")
    else:
        selected = [
            (path, meta, body)
            for path, meta, body in rows
            if (not args.category or args.category == meta["category"])
            and (not args.skill or args.skill == meta["name"])
        ]
        if not selected:
            parser.error("Unknown skill")
        print(f"{len(selected)} skills available in {install(selected, args.host, args.workspace)}")


if __name__ == "__main__":
    main()
