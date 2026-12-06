from __future__ import annotations

import asyncio
import os
from enum import StrEnum
from functools import partial
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Annotated, Literal

import httpx
from pydantic import AwareDatetime, Field, JsonValue, StringConstraints

from ..evidence import Entity, Identifier, Model, Relationship, ShortText, SourceURL
from ..http import ProviderError, request_json
from .base import Collection, Context
from .gansar import api_base

Chain = Literal[
    "btc",
    "doge",
    "eth",
    "bsc",
    "polygon",
    "tron",
    "ton",
    "solana",
    "arbitrum",
    "optimism",
    "avalanche",
]
Direction = Literal["in", "out", "self", "unknown"]
SnapshotID = Annotated[str, StringConstraints(pattern=r"^[a-f0-9]{32}$")]
AddressText = Annotated[str, StringConstraints(min_length=8, max_length=128)]


class Section(StrEnum):
    BALANCES = "balances"
    TRANSACTIONS = "transactions"
    HOLDINGS = "holdings"
    TIMELINE = "timeline"
    COUNTERPARTIES = "counterparties"
    LABELS = "labels"
    CONTRACTS = "contracts"
    PATHS = "paths"
    GRAPH = "graph"


class AddressInput(Model):
    value: AddressText
    chain: Chain | None = None
    max_transactions: int = Field(default=50, ge=1, le=250)

    def chains(self) -> list[Chain]:
        return [self.chain] if self.chain else []

    def entity(self) -> Entity:
        return Entity(type="chain-address", value=f"{self.chain or 'auto'}:{self.value}")


class ViewInput(AddressInput):
    limit: int = Field(default=10, ge=1, le=50)
    offset: int = Field(default=0, ge=0, le=250)


class TransferInput(ViewInput):
    direction: Direction | None = None
    asset: Annotated[str, StringConstraints(min_length=1, max_length=80)] | None = None


class MultiChainInput(Model):
    value: AddressText
    chains: list[Chain] = Field(min_length=2, max_length=11)
    max_transactions: int = Field(default=50, ge=1, le=250)

    def entity(self) -> Entity:
        return Entity(type="multichain-address", value=self.value)


class ENSInput(Model):
    value: Annotated[str, StringConstraints(min_length=5, max_length=255)]

    def entity(self) -> Entity:
        return Entity(type="ens-name", value=self.value)


class NFTInput(Model):
    value: AddressText

    def entity(self) -> Entity:
        return Entity(type="ton-nft", value=self.value)


class OnchainEvidence(Model):
    key: str
    kind: Identifier
    chain: Chain
    value: ShortText
    source: ShortText
    url: SourceURL
    timestamp: AwareDatetime | None
    details: dict[str, JsonValue]


class ProviderState(Model):
    source: ShortText
    status: ShortText


class Investigation(Model):
    id: SnapshotID
    address: AddressText
    chains: list[Chain] = Field(min_length=1, max_length=11)
    status: Literal["complete", "partial", "empty", "unavailable"]
    collected_at: AwareDatetime
    sections: dict[Section, int]
    sources: list[ProviderState] = Field(max_length=100)
    parent_id: SnapshotID | None = None


class BatchAddress(Model):
    address: AddressText
    chains: list[Chain] = Field(default_factory=list, max_length=11)
    max_transactions: int = Field(default=100, ge=1, le=250)


class BatchEntry(Model):
    index: int
    status: Literal["queued", "running", "completed", "error"]
    snapshot_id: SnapshotID | None = None
    code: str | None = None


class BatchState(Model):
    id: SnapshotID
    status: Literal["queued", "running", "completed", "cancelled"]
    entries: list[BatchEntry] = Field(max_length=8)


class ExportResult(Model):
    snapshot_id: SnapshotID
    format: Literal["html", "pdf"]
    path: str
    size: int
    sha256: str


class SectionPage(Model):
    investigation: Investigation
    section: Section
    rows: list[OnchainEvidence] = Field(max_length=50)
    total: int = Field(ge=0, le=250)
    offset: int = Field(ge=0, le=250)
    next_offset: int | None = Field(ge=0, le=250)


class Capabilities(Model):
    chains: list[Chain]
    sections: list[Section]
    operations: list[str]
    max_transactions: int
    snapshot_ttl_seconds: int


class ENSResult(Model):
    name: str
    address: AddressText | None
    source_url: SourceURL
    status: Literal["verified", "unresolved", "partial"]


class NFTResult(Model):
    address: AddressText
    status: Literal["verified", "unresolved", "partial"]
    owners: list[AddressText]
    events: list[OnchainEvidence] = Field(max_length=25)
    source_url: SourceURL


async def capabilities(client: httpx.AsyncClient) -> Capabilities:
    return Capabilities.model_validate(await request_json(client, f"{api_base()}/v2/capabilities"))


async def start_batch(client: httpx.AsyncClient, inputs: list[BatchAddress]) -> BatchState:
    value = await request_json(
        client,
        f"{api_base()}/v2/batches",
        body={
            "investigations": [item.model_dump(mode="json") for item in inputs],
        },
    )
    return BatchState.model_validate(value)


async def batch_status(client: httpx.AsyncClient, batch_id: SnapshotID) -> BatchState:
    value = await request_json(client, f"{api_base()}/v2/batches/{batch_id}")
    batch = BatchState.model_validate(value)
    if batch.id != batch_id:
        raise ProviderError("invalid-response")
    return batch


async def resume(client: httpx.AsyncClient, snapshot_id: SnapshotID, limit: int) -> Investigation:
    value = await request_json(
        client,
        f"{api_base()}/v2/investigations/{snapshot_id}/resume",
        body={"max_transactions": limit},
        timeout=45,
    )
    result = Investigation.model_validate(value)
    if result.parent_id != snapshot_id:
        raise ProviderError("invalid-response")
    return result


async def download_report(
    client: httpx.AsyncClient,
    snapshot_id: SnapshotID,
    format: Literal["html", "pdf"],
    language: Literal["ru", "en"],
) -> ExportResult:
    cap = 24_000_000
    data = bytearray()
    media_type = "text/html" if format == "html" else "application/pdf"
    try:
        async with (
            asyncio.timeout(90),
            client.stream(
                "GET",
                f"{api_base()}/v2/investigations/{snapshot_id}/export",
                params={"format": format, "language": language},
                follow_redirects=False,
                timeout=httpx.Timeout(85, connect=5),
            ) as response,
        ):
            if not response.is_success:
                raise ProviderError("export-unavailable", status=response.status_code)
            if response.headers.get("content-type", "").split(";", 1)[0] != media_type:
                raise ProviderError("invalid-response")
            async for chunk in response.aiter_bytes(chunk_size=65_536):
                if len(data) + len(chunk) > cap:
                    raise ProviderError("response-too-large")
                data.extend(chunk)
    except (TimeoutError, httpx.TimeoutException):
        raise ProviderError("timeout") from None
    except httpx.HTTPError:
        raise ProviderError("transport-error") from None
    if not data or (format == "pdf" and not data.startswith(b"%PDF-")):
        raise ProviderError("invalid-response")
    digest = sha256(data).hexdigest()
    exports = Path(os.getenv("VIBE_DATA_DIR") or ".vibe-osint") / "gansar-exports"
    exports.mkdir(parents=True, exist_ok=True)
    path = exports / f"gansar-{snapshot_id}-{language}-{digest[:12]}.{format}"
    with TemporaryDirectory(prefix=".pending-", dir=exports) as directory:
        candidate = Path(directory) / path.name
        candidate.write_bytes(data)
        if path.exists() and sha256(path.read_bytes()).hexdigest() != digest:
            raise ProviderError("export-file-conflict")
        candidate.replace(path)
    return ExportResult(
        snapshot_id=snapshot_id,
        format=format,
        path=str(path.resolve()),
        size=len(data),
        sha256=digest,
    )


async def launch(
    client: httpx.AsyncClient,
    address: str,
    chains: list[Chain],
    max_transactions: int,
) -> Investigation:
    result = Investigation.model_validate(
        await request_json(
            client,
            f"{api_base()}/v2/investigations",
            timeout=31,
            body={
                "address": address,
                "chains": chains,
                "max_transactions": max_transactions,
            },
        )
    )
    if chains and result.chains != list(dict.fromkeys(chains)):
        raise ProviderError("invalid-response")
    return result


async def investigation(client: httpx.AsyncClient, snapshot_id: SnapshotID) -> Investigation:
    result = Investigation.model_validate(
        await request_json(
            client,
            f"{api_base()}/v2/investigations/{snapshot_id}",
        )
    )
    if result.id != snapshot_id:
        raise ProviderError("invalid-response")
    return result


async def section_page(
    client: httpx.AsyncClient,
    snapshot_id: SnapshotID,
    section: Section,
    *,
    offset: int = 0,
    limit: int = 10,
    chain: Chain | None = None,
    direction: Direction | None = None,
    asset: str | None = None,
) -> SectionPage:
    params = {"offset": offset, "limit": limit}
    params.update(
        {
            name: value
            for name, value in {
                "chain": chain,
                "direction": direction,
                "asset": asset,
            }.items()
            if value is not None
        }
    )
    result = SectionPage.model_validate(
        await request_json(
            client,
            f"{api_base()}/v2/investigations/{snapshot_id}/sections/{section}",
            params=params,
        )
    )
    if (
        result.investigation.id != snapshot_id
        or result.section != section
        or result.offset != offset
        or len(result.rows) > limit
        or (
            result.next_offset is not None
            and (
                result.next_offset != offset + len(result.rows)
                or result.next_offset <= offset
                or result.next_offset >= result.total
            )
        )
    ):
        raise ProviderError("invalid-response")
    return result


async def resolve_ens(client: httpx.AsyncClient, name: str) -> ENSResult:
    return ENSResult.model_validate(
        await request_json(
            client,
            f"{api_base()}/v2/ens/resolve",
            body={"name": name},
            timeout=18,
        )
    )


async def ton_nft(client: httpx.AsyncClient, address: str) -> NFTResult:
    return NFTResult.model_validate(
        await request_json(
            client,
            f"{api_base()}/v2/ton/nft",
            body={"address": address},
            timeout=28,
        )
    )


_RECORD_TYPES = {
    "balance": ("chain-address", "Gansar collected a public balance"),
    "transaction": ("chain-transaction", "Gansar collected a transaction involving the target"),
    "holding": ("onchain-holding", "Gansar collected a token holding observation"),
    "timeline": ("chain-address", "Gansar derived a timeline from the collected activity"),
    "counterparty": ("chain-address", "Gansar observed interactions with this address"),
    "label": ("chain-address", "Gansar collected a provider-reported label"),
    "contract": ("chain-contract", "Gansar collected public contract metadata"),
    "activity-path": ("chain-address", "Gansar identified a path in the collected activity"),
    "graph-edge": ("chain-graph-node", "Gansar generated a source-linked graph edge"),
    "nft-evidence": ("chain-transaction", "Gansar collected evidence for this TON NFT item"),
}


def record_evidence(
    context: Context, batch: Collection, row: OnchainEvidence, subject: Entity
) -> None:
    entity_type, claim = _RECORD_TYPES[row.kind]
    entity = Entity(type=entity_type, value=f"{row.chain}:{row.value}")
    finding = context.observation(
        row.url,
        claim,
        key=row.key,
        published_at=row.timestamp,
        entity=entity,
        metadata={**row.details, "chain": row.chain, "upstream": row.source},
        limitations=["Interpret the source status and coverage for this bounded collection."],
    )
    batch.findings.append(finding)
    if row.kind == "graph-edge":
        source = Entity(type="chain-graph-node", value=f"{row.chain}:{row.details['from']}")
        predicate = "gansar-graph-edge"
    else:
        source, predicate = subject, f"has-{row.kind}"
    if source != entity:
        batch.relationships.append(
            Relationship(
                subject=source,
                predicate=predicate,
                object=entity,
                evidence_ids=[finding.id],
            )
        )


async def collect_view(context: Context, data: ViewInput, *, section: Section) -> Collection:
    root = await launch(context.client, data.value, data.chains(), data.max_transactions)
    if root.status == "unavailable":
        raise ProviderError("upstream-unavailable")
    page = await section_page(
        context.client,
        root.id,
        section,
        offset=data.offset,
        limit=data.limit,
        direction=getattr(data, "direction", None),
        asset=getattr(data, "asset", None),
    )
    subject = Entity(type="chain-address", value=f"{root.chains[0]}:{root.address}")
    batch = Collection(
        partial=root.status == "partial",
        next_offset=page.next_offset,
        reference=root.id,
    )
    for row in page.rows:
        record_evidence(context, batch, row, subject)
    return batch


wallet_balances = partial(collect_view, section=Section.BALANCES)
wallet_transactions = partial(collect_view, section=Section.TRANSACTIONS)
wallet_holdings = partial(collect_view, section=Section.HOLDINGS)
wallet_timeline = partial(collect_view, section=Section.TIMELINE)
wallet_counterparties = partial(collect_view, section=Section.COUNTERPARTIES)
wallet_labels = partial(collect_view, section=Section.LABELS)
contract_metadata = partial(collect_view, section=Section.CONTRACTS)
wallet_paths = partial(collect_view, section=Section.PATHS)
wallet_graph = partial(collect_view, section=Section.GRAPH)


async def multi_chain(context: Context, data: MultiChainInput) -> Collection:
    if len(set(data.chains)) < 2:
        raise ProviderError("distinct-chains-required")
    root = await launch(context.client, data.value, data.chains, data.max_transactions)
    if root.status == "unavailable":
        raise ProviderError("upstream-unavailable")
    page = await section_page(context.client, root.id, Section.BALANCES, limit=30)
    batch = Collection(
        partial=root.status == "partial",
        reference=root.id,
        next_offset=page.next_offset,
    )
    for row in page.rows:
        record_evidence(context, batch, row, context.subject)
    return batch


async def ens_record(context: Context, data: ENSInput) -> Collection:
    result = await resolve_ens(context.client, data.value)
    if not result.address:
        return Collection(partial=result.status == "partial")
    if result.status != "verified":
        raise ProviderError("invalid-response")
    address = Entity(type="chain-address", value=f"eth:{result.address}")
    finding = context.observation(
        result.source_url,
        "Gansar verified the forward Ethereum ENS record",
        metadata={"address": result.address, "name": result.name},
    )
    return Collection(
        [finding],
        [
            Relationship(
                subject=context.subject,
                predicate="resolves-to",
                object=address,
                evidence_ids=[finding.id],
            )
        ],
    )


async def nft_item(context: Context, data: NFTInput) -> Collection:
    result = await ton_nft(context.client, data.value)
    subject = Entity(type="ton-nft", value=result.address)
    batch = Collection(partial=result.status == "partial")
    for owner in result.owners:
        evidence = context.observation(
            result.source_url,
            "Gansar observed an owner field for a verified TON NFT item",
            entity=subject,
            metadata={"owner": owner},
        )
        batch.findings.append(evidence)
        batch.relationships.append(
            Relationship(
                subject=subject,
                predicate="observed-owner",
                object=Entity(type="chain-address", value=f"ton:{owner}"),
                evidence_ids=[evidence.id],
            )
        )
    for row in result.events:
        record_evidence(context, batch, row, subject)
    return batch
