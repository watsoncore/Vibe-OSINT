"""Build Agent Skills from individually authored research procedures."""

import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def emit(pack: dict, row: dict) -> dict:
    identifier = row["id"]
    path = f"skills/{pack['category']}/{identifier}/SKILL.md"
    tools = row.get("tools", pack["tools"])
    implementation = row.get("implementation", pack["implementation"])
    docs = row.get("sources", pack["sources"])
    sample = row.get("example", pack["example"])
    operation = row["operation"]
    test = row["verification"]
    limitation = row["limitation"]
    frontmatter = {
        "name": identifier,
        "description": row["goal"],
        "version": "1.0.0",
        "category": pack["category"],
        "implementation": implementation,
        "requires": {"providers": [], "tools": tools, "env": []},
        "inputs": ["subject"],
        "outputs": ["evidence", "limitations"],
    }
    sections = {
        "Назначение": row["goal"],
        "Когда запускать": f"Scope the request to this question about a public subject. {row['goal']}",
        "Входные данные": f"`subject` is {row.get('input', pack['input'])}. Resolve its canonical spelling before following the procedure.",
        "Источники и инструменты": (
            ", ".join(f"`{tool}`" for tool in tools)
            + ".\n\n"
            + "\n".join(
                f"- [Primary documentation {index}]({url})" for index, url in enumerate(docs, 1)
            )
        ),
        "Порядок исследования": (
            f"1. {operation}\n"
            f"2. Apply this acceptance test. {test}\n"
            "3. Record the canonical source URL, observed date, quoted field or line, and coverage."
        ),
        "LLM-assisted research": (
            f"Give the model the retrieved evidence and this check. {test} "
            "Require a question tied to an existing citation. Read the primary record before accepting the conclusion."
        ),
        "Pivoting": row["pivot"],
        "Проверка совпадений": test,
        "Ошибки и ограничения": limitation,
        "Формат результата": (
            "Use `evidence[]` with `source_url`, `observation` and `state`. "
            "Document the missing field or coverage in `limitations[]` when the test cannot be completed."
        ),
        "Пример запуска": (
            "Use the example subject with the procedure above and preserve the source response. "
            "This example shows the output when the check is inconclusive.\n\n"
            + "```json\n"
            + json.dumps({"subject": sample}, ensure_ascii=False)
            + "\n```\n\n"
            + "```json\n"
            + json.dumps(
                {
                    "evidence": [],
                    "limitations": [limitation],
                },
                ensure_ascii=False,
            )
            + "\n```"
        ),
    }
    document = (
        "---\n"
        + yaml.safe_dump(frontmatter, sort_keys=False, allow_unicode=True)
        + "---\n\n"
        + "\n\n".join(f"## {title}\n\n{body}" for title, body in sections.items())
        + "\n"
    )
    location = ROOT / path
    location.parent.mkdir(parents=True, exist_ok=True)
    location.write_text(document, encoding="utf-8")
    return {
        "id": identifier,
        "name": identifier.replace("-", " ").capitalize(),
        "description": row["goal"],
        "category": pack["category"],
        "implementation": implementation,
        "sources": docs,
        "tools": tools,
        "providers": [],
        "required_env": [],
        "input_schema": "schemas/method-input.json",
        "output_schema": "schemas/method-result.json",
        "workflow_file": path,
        "risk_level": "public",
        "last_verified": None,
    }


def main() -> None:
    catalog = ROOT / "skills/catalog.yaml"
    rows = [
        row
        for row in yaml.safe_load(catalog.read_text("utf-8"))
        if row.get("implementation", "executable") == "executable"
    ]
    ids = {row["id"] for row in rows}
    for path in sorted((ROOT / "scripts/method_packs").glob("*.json")):
        pack = json.loads(path.read_text(encoding="utf-8"))
        for row in pack["methods"]:
            if row["id"] in ids:
                raise ValueError(f"{path.name}: duplicate skill {row['id']}")
            ids.add(row["id"])
            rows.append(emit(pack, row))
    yaml_text = yaml.safe_dump(rows, sort_keys=False, allow_unicode=True, width=110)
    catalog.write_text(yaml_text, encoding="utf-8")
    (ROOT / "catalogs/skills.yaml").write_text(yaml_text, encoding="utf-8")
    print(f"{len(rows)} skills")


if __name__ == "__main__":
    main()
