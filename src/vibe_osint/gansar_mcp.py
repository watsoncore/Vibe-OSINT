from __future__ import annotations

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from pydantic import ValidationError

from .adapters.gansar import (
    BitcoinSummary,
    SupportedChains,
    TransactionPage,
    gansar_address,
    gansar_chains,
    gansar_page,
)
from .http import ProviderError, quiet_transport_logs
from .inputs import BitcoinTransactionsInput
from .workflows import new_client

server = FastMCP("vibe-gansar")


@server.tool()
async def gansar_get_supported_chains() -> SupportedChains:
    """List chains implemented by the read-only Gansar API."""
    try:
        async with new_client() as client:
            return await gansar_chains(client)
    except ProviderError as error:
        raise ToolError(error.code) from None


@server.tool()
async def gansar_analyze_address(address: str) -> BitcoinSummary:
    """Read balance and transaction count for a public Bitcoin mainnet address."""
    try:
        async with new_client() as client:
            return await gansar_address(client, address)
    except ProviderError as error:
        raise ToolError(error.code) from None
    except ValidationError:
        raise ToolError("Invalid address or response") from None


@server.tool()
async def gansar_get_transactions(address: str, limit: int = 5, offset: int = 0) -> TransactionPage:
    """Read a bounded page of Bitcoin address transactions with source links."""
    try:
        inputs = BitcoinTransactionsInput(value=address, limit=limit, offset=offset)
        async with new_client() as client:
            return await gansar_page(client, inputs)
    except ProviderError as error:
        raise ToolError(error.code) from None
    except ValidationError:
        raise ToolError("Invalid paging input, address or response") from None


def main() -> None:
    quiet_transport_logs()
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
