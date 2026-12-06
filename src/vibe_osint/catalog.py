from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Literal

import yaml
from pydantic import Field, ValidationError

from .evidence import Identifier, Model, RunResult, SourceURL
from .workflows import WORKFLOWS

SECTIONS = (
    "Назначение",
    "Когда запускать",
    "Входные данные",
    "Источники и инструменты",
    "Порядок исследования",
    "LLM-assisted research",
    "Pivoting",
    "Проверка совпадений",
    "Ошибки и ограничения",
    "Формат результата",
    "Пример запуска",
)
SkillImplementation = Literal["executable", "instrumental", "methodological"]


class MethodInput(Model):
    subject: str = Field(min_length=1, max_length=400)


class MethodObservation(Model):
    source_url: SourceURL
    observation: str = Field(min_length=1, max_length=800)
    state: Literal["confirmed", "candidate", "inconclusive"]


class MethodResult(Model):
    evidence: list[MethodObservation]
    limitations: list[str]


class Provider(Model):
    id: Identifier
    status: Literal["verified_api", "needs_api_key", "unverified"]
    docs: list[SourceURL] = Field(min_length=1)
    auth_env: list[str] = Field(default_factory=list)
    rate_limit: str
    notes: str
    last_verified: str | None = None


class Skill(Model):
    id: Identifier
    name: str
    category: Identifier
    description: str
    input_schema: str
    output_schema: str
    providers: list[Identifier] = Field(default_factory=list)
    tools: tuple[Identifier, ...] = ("vibe-osint",)
    implementation: SkillImplementation = "executable"
    sources: list[SourceURL] = Field(default_factory=list)
    required_env: list[str] = Field(default_factory=list)
    workflow_file: str
    risk_level: Literal["public", "verified-domain"]
    last_verified: str | None


def data_root() -> Path:
    packaged = Path(__file__).with_name("data")
    return packaged if packaged.is_dir() else Path(__file__).resolve().parents[2]


def providers(root: Path | None = None) -> list[Provider]:
    path = (root or data_root()) / "providers" / "registry.yaml"
    return [Provider.model_validate(item) for item in yaml.safe_load(path.read_text("utf-8"))]


def skills(root: Path | None = None) -> list[Skill]:
    path = (root or data_root()) / "skills" / "catalog.yaml"
    return [Skill.model_validate(item) for item in yaml.safe_load(path.read_text("utf-8"))]


def schema_documents() -> dict[str, dict]:
    from .evidence import CaseReportPage
    from .onchain_research import ResearchInput, ResearchResult

    return {
        "schemas/run-result.json": RunResult.model_json_schema(),
        "schemas/case-report-page.json": CaseReportPage.model_json_schema(),
        "schemas/research-input.json": ResearchInput.model_json_schema(),
        "schemas/research-result.json": ResearchResult.model_json_schema(),
        "schemas/method-input.json": MethodInput.model_json_schema(),
        "schemas/method-result.json": MethodResult.model_json_schema(),
        **{
            f"schemas/{workflow.inputs.__name__}.json": workflow.inputs.model_json_schema()
            for workflow in WORKFLOWS.values()
        },
    }


def _read_skill(root: Path, entry: Skill) -> tuple[dict, dict[str, str]]:
    expected = f"skills/{entry.category}/{entry.id}/SKILL.md"
    if entry.workflow_file != expected:
        raise ValueError(f"{entry.id}: workflow_file must be {expected}")
    document = (root / expected).read_text("utf-8")
    start, boundary, body = document.removeprefix("---\n").partition("\n---\n")
    if not document.startswith("---\n") or not boundary:
        raise ValueError(f"{entry.id}: missing YAML frontmatter")
    frontmatter = yaml.safe_load(start)
    if not isinstance(frontmatter, dict):
        raise TypeError(f"{entry.id}: invalid frontmatter")
    matches = list(re.finditer(r"^#{1,2} (.+)$", body, re.MULTILINE))
    sections = {
        match[1]: body[
            match.end() : matches[i + 1].start() if i + 1 < len(matches) else len(body)
        ].strip()
        for i, match in enumerate(matches)
    }
    return frontmatter, sections


def lint(root: Path | None = None) -> list[str]:
    root = root or data_root()
    errors = []
    try:
        provider_rows = providers(root)
        provider_map = {row.id: row for row in provider_rows}
        entries = skills(root)
    except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
        return [f"Catalog: {exc}"]
    if len(provider_map) != len(provider_rows):
        errors.append("Duplicate provider ID")
    entry_ids = {entry.id for entry in entries}
    if len(entry_ids) != len(entries):
        errors.append("Duplicate skill ID")
    registered = {entry.id for entry in entries if entry.implementation == "executable"}
    if registered != set(WORKFLOWS):
        errors.append(
            f"Catalog and executable workflows differ: {sorted(registered ^ set(WORKFLOWS))}"
        )
    known_files = {entry.workflow_file for entry in entries}
    real_files = {
        path.relative_to(root).as_posix() for path in (root / "skills").glob("*/*/SKILL.md")
    }
    if real_files != known_files:
        errors.append(
            f"Catalog paths and SKILL.md files differ: {sorted(real_files ^ known_files)}"
        )
    for path, model in schema_documents().items():
        try:
            if json.loads((root / path).read_text("utf-8")) != model:
                errors.append(f"{path}: schema differs from runtime model")
        except (OSError, ValueError) as exc:
            errors.append(f"{path}: {exc}")
    names: set[str] = set()
    descriptions: set[str] = set()
    methodologies: set[str] = set()
    signatures: set[tuple] = set()
    for entry in entries:
        try:
            if entry.implementation == "executable":
                workflow = WORKFLOWS[entry.id]
                signature = (workflow.inputs, tuple(step.adapter for step in workflow.steps))
                if signature in signatures:
                    raise ValueError("duplicate executable workflow")
                signatures.add(signature)
                if [step.provider for step in workflow.steps] != entry.providers:
                    raise ValueError("provider order differs from workflow")
                input_model = workflow.inputs
                input_path = f"schemas/{input_model.__name__}.json"
                output_path = "schemas/run-result.json"
                outputs = ["findings", "relationships", "outcomes"]
            else:
                if not entry.tools or not entry.sources or entry.id in WORKFLOWS:
                    raise ValueError("external skill must declare its tools and primary sources")
                input_model = MethodInput
                input_path = "schemas/method-input.json"
                output_path = "schemas/method-result.json"
                outputs = ["evidence", "limitations"]
            env = {key for provider in entry.providers for key in provider_map[provider].auth_env}
            if set(entry.required_env) != env:
                raise ValueError("required ENV differs from provider registry")
            if entry.input_schema != input_path or entry.output_schema != output_path:
                raise ValueError("schema paths differ from the executable workflow")
            frontmatter, sections = _read_skill(root, entry)
            expected = {
                "name": entry.id,
                "description": entry.description,
                "category": entry.category,
                "implementation": entry.implementation,
                "requires": {
                    "providers": entry.providers,
                    "tools": list(entry.tools),
                    "env": entry.required_env,
                },
            }
            if any(frontmatter.get(key) != value for key, value in expected.items()):
                raise ValueError("frontmatter differs from catalog")
            if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", str(frontmatter.get("version", ""))):
                raise ValueError("expected a semantic version")
            if frontmatter.get("inputs") != list(input_model.model_fields):
                raise ValueError("frontmatter inputs differ from runtime input")
            if frontmatter.get("outputs") != outputs:
                raise ValueError("frontmatter outputs differ from result projection")
            if any(len(sections.get(section, "")) < 22 for section in SECTIONS):
                raise ValueError("missing or empty mandatory section")
            sources = [
                *entry.sources,
                *(url for item in entry.providers for url in provider_map[item].docs),
            ]
            if not any(url in sections["Источники и инструменты"] for url in sources):
                raise ValueError("missing provider documentation link")
            for collection, value in (
                (names, entry.name),
                (descriptions, entry.description),
                (methodologies, sections["Порядок исследования"]),
            ):
                normalized = re.sub(r"[\W_]+", " ", value.casefold()).strip()
                if normalized in collection:
                    raise ValueError("duplicate name, description or methodology")
                collection.add(normalized)
            examples = re.findall(r"```json\n(.*?)\n```", sections["Пример запуска"], re.DOTALL)
            if len(examples) != 2 or not isinstance(json.loads(examples[1]), dict):
                raise ValueError("provide JSON input and output examples")
            input_model.model_validate_json(examples[0])
            if entry.implementation != "executable":
                MethodResult.model_validate_json(examples[1])
        except (KeyError, OSError, TypeError, ValueError, ValidationError, yaml.YAMLError) as exc:
            errors.append(f"{entry.id}: {exc}")
    return errors
