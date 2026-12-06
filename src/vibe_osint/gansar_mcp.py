from __future__ import annotations

from typing import Annotated, Literal

from mcp.server.fastmcp import FastMCP
from mcp.server.fastmcp.exceptions import ToolError
from pydantic import Field, ValidationError

from .adapters import gansar_v2 as native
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


async def _native_call(function, *args, **kwargs):
    try:
        async with new_client() as client:
            return await function(client, *args, **kwargs)
    except ProviderError as error:
        raise ToolError(error.code) from None
    except ValidationError:
        raise ToolError("Invalid Gansar response") from None
    except OSError:
        raise ToolError("Gansar export directory unavailable") from None


@server.tool()
async def gansar_get_supported_chains() -> SupportedChains:
    """List chains implemented by the read-only Gansar API."""
    try:
        async with new_client() as client:
            try:
                supported = await native.capabilities(client)
            except ProviderError as error:
                if error.status != 404:
                    raise
                return await gansar_chains(client)
            return SupportedChains(chains=supported.chains)
    except ProviderError as error:
        raise ToolError(error.code) from None
    except ValidationError:
        raise ToolError("Invalid Gansar response") from None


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


@server.tool()
async def gansar_capabilities() -> native.Capabilities:
    """Discover the installed Gansar version's networks, evidence sections and operations."""
    return await _native_call(native.capabilities)


@server.tool()
async def gansar_investigate_address(
    address: native.AddressText,
    chains: Annotated[list[native.Chain], Field(max_length=11)],
    max_transactions: Annotated[int, Field(ge=1, le=250)] = 100,
) -> native.Investigation:
    """Collect a read-only blockchain snapshot. An empty chains list selects native detection."""
    return await _native_call(native.launch, address, chains, max_transactions)


@server.tool()
async def gansar_investigation(snapshot_id: native.SnapshotID) -> native.Investigation:
    """Read the status, provider coverage and section sizes of an existing snapshot."""
    return await _native_call(native.investigation, snapshot_id)


@server.tool()
async def gansar_investigation_section(
    snapshot_id: native.SnapshotID,
    section: native.Section,
    offset: Annotated[int, Field(ge=0, le=250)] = 0,
    limit: Annotated[int, Field(ge=1, le=50)] = 10,
    chain: native.Chain | None = None,
    direction: native.Direction | None = None,
    asset: Annotated[str, Field(min_length=1, max_length=80)] | None = None,
) -> native.SectionPage:
    """Read a stable page. Transaction pages can be filtered by direction and asset."""
    return await _native_call(
        native.section_page,
        snapshot_id,
        section,
        offset=offset,
        limit=limit,
        chain=chain,
        direction=direction,
        asset=asset,
    )


@server.tool()
async def gansar_resolve_ens(
    name: Annotated[str, Field(min_length=5, max_length=255)],
) -> native.ENSResult:
    """Resolve an Ethereum ENS name and return Gansar's forward verification status."""
    return await _native_call(native.resolve_ens, name)


@server.tool()
async def gansar_investigate_ton_nft(address: native.AddressText) -> native.NFTResult:
    """Read bounded, verified on-chain evidence for one TON NFT item."""
    return await _native_call(native.ton_nft, address)


@server.tool()
async def gansar_start_batch(
    investigations: Annotated[list[native.BatchAddress], Field(min_length=1, max_length=8)],
) -> native.BatchState:
    """Queue up to eight public address investigations in a detached Gansar batch."""
    return await _native_call(native.start_batch, investigations)


@server.tool()
async def gansar_batch_status(batch_id: native.SnapshotID) -> native.BatchState:
    """Read per-address completion, errors and snapshot identifiers for a batch."""
    return await _native_call(native.batch_status, batch_id)


@server.tool()
async def gansar_resume_investigation(
    snapshot_id: native.SnapshotID,
    max_transactions: Annotated[int, Field(ge=1, le=250)] = 100,
) -> native.Investigation:
    """Continue an existing investigation from its source cursors into a new snapshot."""
    return await _native_call(native.resume, snapshot_id, max_transactions)


@server.tool()
async def gansar_export_snapshot(
    snapshot_id: native.SnapshotID,
    format: Literal["html", "pdf"] = "html",
    language: Literal["ru", "en"] = "ru",
) -> native.ExportResult:
    """Write a native HTML or PDF snapshot to the local Gansar exports directory."""
    return await _native_call(native.download_report, snapshot_id, format, language)


def main() -> None:
    quiet_transport_logs()
    server.run(transport="stdio")


if __name__ == "__main__":
    main()
