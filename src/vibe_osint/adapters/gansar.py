from __future__ import annotations

import os
from typing import Annotated, Literal
from urllib.parse import urlsplit

import httpx
from pydantic import AwareDatetime, Field, StringConstraints

from ..evidence import Entity, Model, Relationship, SourceURL
from ..http import ProviderError, request_json
from ..inputs import BitcoinInput, BitcoinTransactionsInput
from .base import Collection, Context

TxHash = Annotated[str, StringConstraints(pattern=r"^[0-9a-f]{64}$")]


class SupportedChains(Model):
    chains: list[Literal["btc"]]


class BitcoinSummary(Model):
    chain: Literal["btc"] = "btc"
    address: str
    source_url: SourceURL
    balance_sats: int | None
    tx_count: int | None = Field(ge=0)
    partial: bool


class BitcoinTransaction(Model):
    txid: TxHash
    source_url: SourceURL
    timestamp: AwareDatetime | None
    direction: Literal["in", "out", "self", "unknown"]
    net_sats: int | None
    confirmed: bool


class TransactionPage(Model):
    chain: Literal["btc"] = "btc"
    address: str
    transactions: list[BitcoinTransaction] = Field(max_length=25)
    offset: int = Field(ge=0, le=99)
    next_offset: int | None = Field(ge=1, le=99)
    partial: bool


def api_base() -> str:
    value = os.getenv("VIBE_GANSAR_API_URL") or "http://127.0.0.1:8765"
    parts = urlsplit(value)
    local = parts.hostname in {"localhost", "127.0.0.1", "::1"}
    if (
        not parts.hostname
        or parts.username is not None
        or parts.query
        or parts.fragment
        or parts.scheme not in ({"http", "https"} if local else {"https"})
    ):
        raise ProviderError("invalid-api-url")
    return value.rstrip("/")


async def gansar_chains(client: httpx.AsyncClient) -> SupportedChains:
    response = await request_json(client, f"{api_base()}/v1/chains")
    if response != {"chains": ["btc"]}:
        raise ProviderError("invalid-response")
    return SupportedChains.model_validate(response)


async def gansar_address(client: httpx.AsyncClient, address: str) -> BitcoinSummary:
    address = BitcoinInput(value=address).entity().value
    response = BitcoinSummary.model_validate(
        await request_json(
            client,
            f"{api_base()}/v1/bitcoin/addresses/{address}",
            timeout=25,
        )
    )
    if response.address != address:
        raise ProviderError("invalid-response")
    return response


async def gansar_page(
    client: httpx.AsyncClient, inputs: BitcoinTransactionsInput
) -> TransactionPage:
    address = inputs.entity().value
    response = TransactionPage.model_validate(
        await request_json(
            client,
            f"{api_base()}/v1/bitcoin/addresses/{address}/transactions",
            params={"limit": inputs.limit, "offset": inputs.offset},
            timeout=25,
        )
    )
    if response.address != address or response.offset != inputs.offset:
        raise ProviderError("invalid-response")
    return response


async def gansar_summary(context: Context, data: BitcoinInput) -> Collection:
    summary = await gansar_address(context.client, data.value)
    if summary.balance_sats is None and summary.tx_count is None:
        raise ProviderError("incomplete-address")
    return Collection(
        [
            context.observation(
                summary.source_url,
                "Gansar collected a Bitcoin mainnet address summary",
                key=f"{summary.balance_sats}:{summary.tx_count}",
                metadata={
                    "balance_sats": summary.balance_sats,
                    "transaction_count": summary.tx_count,
                    "partial": summary.partial,
                },
                limitations=[
                    "Explorer balance can include mempool activity. Address ownership is unknown."
                ],
            )
        ],
        partial=summary.partial,
    )


async def gansar_transactions(context: Context, data: BitcoinTransactionsInput) -> Collection:
    page = await gansar_page(context.client, data)
    result = Collection(partial=page.partial, next_offset=page.next_offset)
    for transaction in page.transactions:
        entity = Entity(type="bitcoin-transaction", value=transaction.txid)
        finding = context.observation(
            transaction.source_url,
            f"Gansar associated this transaction with {context.subject.value}",
            key="confirmed" if transaction.confirmed else "mempool",
            entity=entity,
            published_at=transaction.timestamp,
            metadata={
                "direction": transaction.direction,
                "net_sats": transaction.net_sats,
                "confirmed": transaction.confirmed,
            },
            limitations=["Net flow describes this address within the transaction."],
        )
        result.findings.append(finding)
        result.relationships.append(
            Relationship(
                subject=context.subject,
                predicate="appears-in-transaction",
                object=entity,
                evidence_ids=[finding.id],
            )
        )
    return result
