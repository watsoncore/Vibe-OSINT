from __future__ import annotations

import argparse
import asyncio
import json
import sqlite3
import sys
from pathlib import Path

from pydantic import TypeAdapter, ValidationError

from .catalog import lint, providers, schema_documents, skills
from .ecosystem import CATALOG_KINDS, discover, export_skills, skill_destination
from .evidence import CaseName, EvidenceId
from .http import ProviderError, quiet_transport_logs
from .ledger import Ledger
from .llm import capability_check, suggest
from .onchain_research import ResearchInput, research
from .reporting import case_report, compare_findings, markdown
from .workflows import WORKFLOWS, execute, new_client

_CASE_NAME = TypeAdapter(CaseName)
_EVIDENCE_ID = TypeAdapter(EvidenceId)


def _json(value: object) -> str:
    return json.dumps(value, indent=2)


def _emit(text: str, output: Path | None = None) -> None:
    if output is None:
        if hasattr(sys.stdout, "reconfigure"):
            sys.stdout.reconfigure(errors="backslashreplace")
        print(text.rstrip())
    else:
        output.write_text(text.rstrip() + "\n", encoding="utf-8")


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="vibe-osint")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("skills", help="List catalog skills and their requirements")
    commands.add_parser("providers", help="Show provider status and official documentation")
    catalog = commands.add_parser(
        "catalog", help="Discover skills, providers, tools and agent integrations"
    )
    catalog.add_argument("kind", choices=CATALOG_KINDS)
    export = commands.add_parser("export-skills", help="Export portable Agent Skills directories")
    export.add_argument("destination", type=Path)
    export.add_argument("--skill")
    export.add_argument(
        "--implementation", choices=("executable", "instrumental", "methodological")
    )
    install = commands.add_parser(
        "install-skills", help="Install portable skills in an agent workspace"
    )
    install.add_argument("host", choices=("codex", "claude-code", "hermes"))
    install.add_argument("--workspace", type=Path)
    install.add_argument("--skill")
    install.add_argument(
        "--implementation", choices=("executable", "instrumental", "methodological")
    )
    commands.add_parser("skill-lint", help="Check the catalog, methods, examples and schemas")
    commands.add_parser("llm-check", help="Check function-calling support on a local model")

    run = commands.add_parser("run", help="Run a workflow and record source evidence")
    run.add_argument("skill", choices=sorted(WORKFLOWS))
    run.add_argument("value", nargs="?")
    run.add_argument("--case", default="default")
    run.add_argument("--from-evidence", help="Link this query to an existing finding in the case")
    inputs = run.add_mutually_exclusive_group()
    inputs.add_argument("--input-json", help="Complete workflow input as JSON")
    inputs.add_argument("--input-file", type=Path, help="Read workflow input from a UTF-8 file")
    run.add_argument("--limit", type=int)
    run.add_argument("--page", type=int)
    run.add_argument("--offset", type=int)
    run.add_argument("--chain")
    run.add_argument("--chains", nargs="+")
    run.add_argument("--max-transactions", type=int)
    run.add_argument("--direction")
    run.add_argument("--asset")

    report = commands.add_parser("report", help="Export recorded evidence and outcomes")
    report.add_argument("case")
    report.add_argument("--format", choices=("json", "markdown", "graph"), default="json")
    report.add_argument("--output", type=Path)

    compare = commands.add_parser("compare", help="Compare identifiers and provenance of findings")
    compare.add_argument("case")
    compare.add_argument("left")
    compare.add_argument("right")

    investigate = commands.add_parser(
        "investigate-chain", help="Run bounded public blockchain research"
    )
    investigate.add_argument("value")
    investigate.add_argument("--case", default="default")
    investigate.add_argument("--chain")
    investigate.add_argument("--max-transactions", type=int, default=50)
    investigate.add_argument("--max-steps", type=int, default=3)
    investigate.add_argument("--llm", action="store_true")

    proposals = commands.add_parser(
        "suggest", help="Ask the local model for cited review questions"
    )
    proposals.add_argument("case")
    schema = commands.add_parser("schema", help="Print a runtime JSON Schema")
    schema.add_argument("name", choices=sorted(Path(path).stem for path in schema_documents()))
    return parser


async def _run(args: argparse.Namespace) -> int:
    case = _CASE_NAME.validate_python(args.case)
    ledger = Ledger()
    parent_id = None
    if args.from_evidence is not None:
        parent_id = _EVIDENCE_ID.validate_python(args.from_evidence)
        if ledger.finding(case, parent_id) is None:
            raise ValueError("Source evidence is absent from the specified case")
    fields = {
        key: getattr(args, key)
        for key in (
            "value",
            "limit",
            "page",
            "offset",
            "chain",
            "chains",
            "max_transactions",
            "direction",
            "asset",
        )
        if getattr(args, key) is not None
    }
    if args.input_json is not None or args.input_file is not None:
        if fields:
            raise ValueError("Input JSON cannot be combined with positional or field arguments")
        raw = args.input_file.read_text("utf-8") if args.input_file else args.input_json
        fields = json.loads(raw)
        if not isinstance(fields, dict):
            raise ValueError("Input JSON must be an object")
    async with new_client() as client:
        result = await execute(client, args.skill, fields, case, parent_evidence_id=parent_id)
    ledger.record(result)
    _emit(_json(result.model_dump(mode="json")))
    return 2 if all(outcome.state in {"error", "skipped"} for outcome in result.outcomes) else 0


async def _research(args: argparse.Namespace) -> int:
    data = ResearchInput(
        value=args.value,
        chain=args.chain,
        max_transactions=args.max_transactions,
        max_steps=args.max_steps,
        use_model=args.llm,
    )
    async with new_client() as client:
        result = await research(client, Ledger(), data, args.case)
    _emit(_json(result.model_dump(mode="json")))
    return 0 if result.steps else 2


def lint_main() -> int:
    errors = lint()
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 2
    print(f"{len(skills())} skills passed lint")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    quiet_transport_logs()
    try:
        if args.command == "run":
            return asyncio.run(_run(args))
        if args.command == "investigate-chain":
            return asyncio.run(_research(args))
        if args.command == "skill-lint":
            return lint_main()
        if args.command == "skills":
            _emit(_json([item.model_dump(mode="json") for item in skills()]))
        elif args.command == "providers":
            _emit(_json([item.model_dump(mode="json") for item in providers()]))
        elif args.command == "catalog":
            _emit(_json(discover(args.kind).model_dump(mode="json")))
        elif args.command == "export-skills":
            _emit(
                _json({"written": export_skills(args.destination, args.skill, args.implementation)})
            )
        elif args.command == "install-skills":
            destination = skill_destination(args.host, args.workspace)
            count = export_skills(destination, args.skill, args.implementation)
            _emit(_json({"written": count, "destination": str(destination.resolve())}))
        elif args.command == "schema":
            _emit(_json(schema_documents()[f"schemas/{args.name}.json"]))
        elif args.command == "report":
            report = case_report(Ledger(), _CASE_NAME.validate_python(args.case))
            if not report["run_count"]:
                raise ValueError("Case has no recorded runs")
            formats = {
                "json": lambda: _json(report),
                "markdown": lambda: markdown(report),
                "graph": lambda: _json(report["graph"]),
            }
            _emit(formats[args.format](), args.output)
        elif args.command == "suggest":
            findings = Ledger().findings(_CASE_NAME.validate_python(args.case))
            _emit(_json(asyncio.run(suggest(findings)).model_dump(mode="json")))
        elif args.command == "compare":
            ledger = Ledger()
            case = _CASE_NAME.validate_python(args.case)
            left = ledger.finding(case, _EVIDENCE_ID.validate_python(args.left))
            right = ledger.finding(case, _EVIDENCE_ID.validate_python(args.right))
            if left is None or right is None:
                raise ValueError("Both findings must exist in the specified case")
            _emit(_json(compare_findings(left, right)))
        elif args.command == "llm-check":
            supports_tools = asyncio.run(capability_check())
            _emit(_json({"supports_tools": supports_tools}))
            return 0 if supports_tools else 2
    except ValidationError as error:
        print(
            error.json(include_url=False, include_context=False, include_input=False),
            file=sys.stderr,
        )
        return 2
    except (ValueError, OSError, ProviderError) as error:
        print(str(error), file=sys.stderr)
        return 2
    except sqlite3.Error:
        print("Evidence ledger unavailable", file=sys.stderr)
        return 2
    return 0
