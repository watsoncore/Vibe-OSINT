"""Serve Granger-Skills calculations over read-only MCP."""

from calculations import calculate
from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from mcp.types import ToolAnnotations

server = FastMCP("granger-calculations")


@server.tool(annotations=ToolAnnotations(readOnlyHint=True, destructiveHint=False))
def calculate_public_analysis(operation: str, records_json: str) -> dict:
    """Calculate exact amounts, temporal paths, degree, duplicates, median, MAD or evidence IDs from supplied rows."""
    try:
        return calculate(operation, records_json)
    except ValueError as error:
        raise ToolError(str(error)) from None


if __name__ == "__main__":
    server.run(transport="stdio")
