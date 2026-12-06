from __future__ import annotations

import sqlite3
from typing import Annotated

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from pydantic import Field, ValidationError

from .catalog import Skill, SkillImplementation, data_root, skills
from .ecosystem import CatalogKind, CatalogPage, discover
from .evidence import CaseName, CaseReportPage, Identifier, RunResult
from .http import quiet_transport_logs
from .ledger import Ledger
from .onchain_research import ResearchInput, ResearchResult, research
from .reporting import case_report
from .workflows import execute, new_client

server = FastMCP("vibe-osint")


@server.tool()
def list_public_skills() -> list[Skill]:
    """List public workflows and their input schema names."""
    return [
        skill
        for skill in skills()
        if skill.risk_level == "public" and skill.implementation == "executable"
    ]


@server.tool()
def discover_components(
    kind: CatalogKind,
    limit: Annotated[int, Field(ge=1, le=50)] = 25,
    offset: Annotated[int, Field(ge=0)] = 0,
    implementation: SkillImplementation | None = None,
    category: Identifier | None = None,
) -> CatalogPage:
    """Discover registered skills, provider contracts, MCP servers and agent frameworks."""
    catalog = discover(kind)
    if kind == "skills":
        catalog.entries = [
            row
            for row in catalog.entries
            if row["risk_level"] == "public"
            and (implementation is None or row["implementation"] == implementation)
            and (category is None or row["category"] == category)
        ]
    catalog.total = len(catalog.entries)
    catalog.next_offset = offset + limit if offset + limit < catalog.total else None
    catalog.entries = catalog.entries[offset : offset + limit]
    return catalog


@server.tool()
def read_public_skill(skill: Identifier) -> str:
    """Read the exact workflow, sources and verification steps for a public skill."""
    plan = next((entry for entry in skills() if entry.id == skill), None)
    if plan is None or plan.risk_level != "public":
        raise ToolError("Unknown public skill")
    return (data_root() / plan.workflow_file).read_text(encoding="utf-8")


@server.tool()
async def run_public_research(skill: Identifier, inputs: dict, case: CaseName) -> RunResult:
    """Run one public workflow, record source evidence and report each provider outcome."""
    plan = next((entry for entry in skills() if entry.id == skill), None)
    if plan is None or plan.risk_level != "public" or plan.implementation != "executable":
        raise ToolError("Unknown public workflow")
    try:
        async with new_client() as client:
            result = await execute(client, skill, inputs, case)
        Ledger().record(result)
    except ValidationError as error:
        raise ToolError(
            error.json(
                include_input=False,
                include_context=False,
                include_url=False,
            )
        ) from None
    except (OSError, sqlite3.Error):
        raise ToolError("Evidence ledger unavailable") from None
    return result


@server.tool()
def get_case_report(
    case: CaseName,
    limit: Annotated[int, Field(ge=1, le=50)] = 20,
    offset: Annotated[int, Field(ge=0)] = 0,
) -> CaseReportPage:
    """Return the locally recorded case timeline, source outcomes and graph."""
    report = case_report(Ledger(), case, public_only=True)
    if not report["run_count"]:
        raise ToolError("Unknown case")
    window = report["findings"][offset : offset + limit]
    ids = {item["id"] for item in window}
    edges = []
    for edge in report["graph"]["edges"]:
        matching = sorted(ids.intersection(edge["evidence_ids"]))
        if matching:
            edges.append({**edge, "evidence_ids": matching})
    return CaseReportPage.model_validate(
        {
            "case": report["case"],
            "run_count": report["run_count"],
            "outcomes": report["outcomes"],
            "findings": window,
            "edges": edges[:100],
            "next_offset": offset + limit if offset + limit < len(report["findings"]) else None,
        }
    )


@server.tool()
async def research_public_address(inputs: ResearchInput, case: CaseName) -> ResearchResult:
    """Run bounded public blockchain research and record each evidence step in the case."""
    try:
        async with new_client() as client:
            return await research(client, Ledger(), inputs, case)
    except (OSError, sqlite3.Error):
        raise ToolError("Evidence ledger unavailable") from None


def main() -> None:
    quiet_transport_logs()
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
