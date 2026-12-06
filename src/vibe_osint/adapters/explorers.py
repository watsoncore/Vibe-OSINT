from __future__ import annotations

from typing import Annotated

from pydantic import StringConstraints

from ..evidence import Entity, Model, Relationship
from ..http import ProviderError, as_dict, request_json
from .base import Collection, Context, timestamp

BLOCKSCOUT = "https://eth.blockscout.com"
BLOCKSTREAM = "https://blockstream.info"


class EthereumExplorerInput(Model):
    value: Annotated[str, StringConstraints(pattern=r"^0x[0-9a-fA-F]{40}$")]

    def entity(self) -> Entity:
        return Entity(type="chain-address", value=f"eth:{self.value.lower()}")


class BitcoinTransactionInput(Model):
    value: Annotated[str, StringConstraints(pattern=r"^[a-fA-F0-9]{64}$", to_lower=True)]

    def entity(self) -> Entity:
        return Entity(type="chain-transaction", value=f"btc:{self.value}")


async def blockscout_address(context: Context, data: EthereumExplorerInput) -> Collection:
    value = data.value.lower()
    result = await request_json(
        context.client,
        f"{BLOCKSCOUT}/api/v2/addresses/{value}",
        empty_404=True,
    )
    if result is None:
        return Collection()
    row = as_dict(result)
    if str(row.get("hash")).casefold() != value or not isinstance(row.get("is_contract"), bool):
        raise ProviderError("invalid-response")
    observation = context.observation(
        f"{BLOCKSCOUT}/address/{value}",
        "Blockscout reports public Ethereum address state",
        metadata={
            key: row.get(key)
            for key in (
                "is_contract",
                "is_verified",
                "proxy_type",
                "coin_balance",
                "block_number_balance_updated_at",
                "creation_transaction_hash",
            )
        },
        limitations=["The address observation depends on the state indexed by this explorer."],
    )
    return Collection([observation])


async def blockscout_token(context: Context, data: EthereumExplorerInput) -> Collection:
    value = data.value.lower()
    result = await request_json(
        context.client,
        f"{BLOCKSCOUT}/api/v2/tokens/{value}",
        empty_404=True,
    )
    if result is None:
        return Collection()
    row = as_dict(result)
    if str(row.get("address_hash")).casefold() != value or not isinstance(row.get("type"), str):
        raise ProviderError("invalid-response")
    entity = Entity(type="chain-contract", value=f"eth:{value}")
    observation = context.observation(
        f"{BLOCKSCOUT}/token/{value}",
        "Blockscout indexed an Ethereum token contract",
        entity=entity,
        metadata={
            key: row.get(key)
            for key in (
                "type",
                "name",
                "symbol",
                "decimals",
                "total_supply",
                "holders_count",
            )
        },
        limitations=["Indexed holder totals and supply describe this explorer's current coverage."],
    )
    return Collection([observation])


async def blockstream_confirmation(context: Context, data: BitcoinTransactionInput) -> Collection:
    value = data.value
    result = await request_json(
        context.client,
        f"{BLOCKSTREAM}/api/tx/{value}/status",
        empty_404=True,
    )
    if result is None:
        return Collection()
    row = as_dict(result)
    confirmed = row.get("confirmed")
    if not isinstance(confirmed, bool):
        raise ProviderError("invalid-response")
    block_hash = row.get("block_hash")
    height = row.get("block_height")
    block_time = timestamp(row.get("block_time"))
    if confirmed and (
        not isinstance(block_hash, str)
        or len(block_hash) != 64
        or type(height) is not int
        or height < 0
        or block_time is None
    ):
        raise ProviderError("invalid-response")
    finding = context.observation(
        f"{BLOCKSTREAM}/tx/{value}",
        "Blockstream Esplora returned Bitcoin confirmation status",
        published_at=block_time if confirmed else None,
        metadata={
            "confirmed": confirmed,
            "block_hash": block_hash if confirmed else None,
            "block_height": height if confirmed else None,
        },
        limitations=["Block inclusion describes the state observed at collection time."],
    )
    edges = (
        [
            Relationship(
                subject=context.subject,
                predicate="included-in",
                object=Entity(type="bitcoin-block", value=block_hash),
                evidence_ids=[finding.id],
            )
        ]
        if confirmed
        else []
    )
    return Collection([finding], edges)
