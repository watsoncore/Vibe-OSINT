from __future__ import annotations

import sqlite3
from typing import Annotated, Literal

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from pydantic import Field, ValidationError

from .catalog import Skill, skills
from .evidence import CaseName, CaseReportPage, RunResult
from .http import quiet_transport_logs
from .ledger import Ledger
from .reporting import case_report
from .workflows import execute, new_client

server = FastMCP("vibe-osint")
PublicSkill = Literal[
    "github-repository-record",
    "github-release-history",
    "project-web-mentions",
    "project-context-excerpts",
    "username-mention-research",
    "telegram-mention-research",
    "domain-intelligence",
    "ip-intelligence",
    "legal-entity-identifier",
    "latest-public-breach",
    "blockchain-wallet-research",
    "bitcoin-transaction-history",
]


@server.tool()
def list_public_skills() -> list[Skill]:
    """List public workflows and their input schema names."""
    return [skill for skill in skills() if skill.risk_level == "public"]


@server.tool()
async def run_public_research(skill: PublicSkill, inputs: dict, case: CaseName) -> RunResult:
    """Run one public workflow, record source evidence and report each provider outcome."""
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


def main() -> None:
    quiet_transport_logs()
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
