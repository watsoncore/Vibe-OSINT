"""Read saved Gansar snapshots through Hermione's read-only MCP policy."""

from __future__ import annotations

import argparse
import os

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from mcp.types import ToolAnnotations
from pydantic import TypeAdapter, ValidationError

from vibe_osint.adapters.gansar import api_base
from vibe_osint.adapters.gansar_v2 import Section, SnapshotID
from vibe_osint.gansar_mcp import (
    gansar_capabilities,
    gansar_investigation,
    gansar_investigation_section,
)

server = FastMCP("granger-gansar-read")
read_only = ToolAnnotations(readOnlyHint=True, destructiveHint=False)
snapshot_type = TypeAdapter(SnapshotID)


def _snapshot_id(value: str) -> str:
    try:
        return snapshot_type.validate_python(value)
    except ValidationError:
        raise ToolError("Invalid snapshot ID") from None


@server.tool(annotations=read_only)
async def get_gansar_capabilities() -> dict:
    """Read the networks and supported views of the local Gansar API."""
    return (await gansar_capabilities()).model_dump(mode="json")


@server.tool(annotations=read_only)
async def get_gansar_snapshot(snapshot_id: str) -> dict:
    """Read status, coverage and available views of a saved Gansar snapshot."""
    return (await gansar_investigation(_snapshot_id(snapshot_id))).model_dump(mode="json")


@server.tool(annotations=read_only)
async def get_gansar_section(
    snapshot_id: str, section: str, limit: int = 5, offset: int = 0
) -> dict:
    """Read one evidence page from a saved public Gansar snapshot."""
    try:
        view = Section(section)
    except ValueError:
        raise ToolError("Invalid snapshot section") from None
    if not 1 <= limit <= 5 or not 0 <= offset <= 250:
        raise ToolError("Use a page size from 1 to 5 and an offset from 0 to 250")
    page = await gansar_investigation_section(
        _snapshot_id(snapshot_id), view, offset=offset, limit=limit
    )
    return page.model_dump(mode="json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--api-url")
    args = parser.parse_args()
    if args.api_url:
        os.environ["VIBE_GANSAR_API_URL"] = args.api_url
    api_base()
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
