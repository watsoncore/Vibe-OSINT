from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Any
from uuid import uuid4

import httpx
from pydantic import TypeAdapter

from .adapters import explorers, gansar, gansar_v2, public_data, registries, search
from .adapters.base import Adapter, Collection, Context
from .evidence import CaseName, Entity, Model, ProviderOutcome, RunResult
from .http import ProviderError
from .inputs import (
    BitcoinInput,
    BitcoinTransactionsInput,
    BreachCatalogInput,
    DomainInput,
    IPInput,
    LEIInput,
    OrganizationHandleInput,
    ProjectInput,
    ReleasesInput,
    RepositoryInput,
    TelegramInput,
)


@dataclass(frozen=True)
class Step:
    provider: str
    adapter: Adapter
    timeout_seconds: int = 28


@dataclass(frozen=True)
class Workflow:
    inputs: type[Model]
    steps: tuple[Step, ...]
    required_first: bool = False


WORKFLOWS = {
    **{
        name: Workflow(inputs, (Step(provider, adapter),))
        for name, provider, inputs, adapter in (
            ("crossref-doi-metadata", "crossref", public_data.DOIInput, public_data.crossref_work),
            ("datacite-doi-relations", "datacite", public_data.DOIInput, public_data.datacite_work),
            (
                "usgs-event-catalog",
                "usgs-event",
                public_data.EarthquakeEventInput,
                public_data.usgs_event,
            ),
            (
                "federal-register-record",
                "federal-register",
                public_data.RegisterDocumentInput,
                public_data.federal_document,
            ),
            (
                "world-bank-period-value",
                "world-bank",
                public_data.WorldBankInput,
                public_data.world_bank_value,
            ),
            (
                "dns-exact-caa-observation",
                "google-doh",
                public_data.DNSPolicyInput,
                public_data.published_caa,
            ),
        )
    },
    "github-repository-record": Workflow(
        RepositoryInput, (Step("github", search.github_repository),)
    ),
    "github-release-history": Workflow(ReleasesInput, (Step("github", search.github_releases),)),
    "project-web-mentions": Workflow(
        ProjectInput,
        (
            Step("brave-search", search.brave_web),
            Step("github", search.github_project_search),
        ),
    ),
    "project-context-excerpts": Workflow(
        ProjectInput, (Step("brave-context", search.brave_context),)
    ),
    "username-mention-research": Workflow(
        OrganizationHandleInput,
        (
            Step("github", search.github_organization),
            Step("brave-search", search.brave_web),
            Step("tgstat", search.tgstat_search),
        ),
        required_first=True,
    ),
    "telegram-mention-research": Workflow(TelegramInput, (Step("tgstat", search.tgstat_search),)),
    "domain-intelligence": Workflow(DomainInput, (Step("iana-rdap", registries.rdap_domain),)),
    "ip-intelligence": Workflow(IPInput, (Step("ripestat", registries.ripe_network),)),
    "legal-entity-identifier": Workflow(LEIInput, (Step("gleif", registries.gleif_record),)),
    "latest-public-breach": Workflow(
        BreachCatalogInput, (Step("hibp-public", registries.hibp_latest),)
    ),
    "leak-exposure-audit": Workflow(
        DomainInput, (Step("hibp-subscription", registries.hibp_domain_summary),)
    ),
    "blockchain-wallet-research": Workflow(BitcoinInput, (Step("gansar", gansar.gansar_summary),)),
    "bitcoin-transaction-history": Workflow(
        BitcoinTransactionsInput, (Step("gansar", gansar.gansar_transactions),)
    ),
    "ethereum-address-state": Workflow(
        explorers.EthereumExplorerInput,
        (Step("blockscout", explorers.blockscout_address),),
    ),
    "ethereum-token-supply": Workflow(
        explorers.EthereumExplorerInput,
        (Step("blockscout", explorers.blockscout_token),),
    ),
    "bitcoin-confirmation-check": Workflow(
        explorers.BitcoinTransactionInput,
        (Step("blockstream-esplora", explorers.blockstream_confirmation),),
    ),
    **{
        name: Workflow(inputs, (Step("gansar-agent-api", adapter, timeout_seconds=36),))
        for name, inputs, adapter in (
            ("wallet-balance-intelligence", gansar_v2.ViewInput, gansar_v2.wallet_balances),
            ("transaction-flow-research", gansar_v2.TransferInput, gansar_v2.wallet_transactions),
            ("wallet-token-inventory", gansar_v2.ViewInput, gansar_v2.wallet_holdings),
            ("wallet-activity-timeline", gansar_v2.ViewInput, gansar_v2.wallet_timeline),
            ("wallet-counterparty-analysis", gansar_v2.ViewInput, gansar_v2.wallet_counterparties),
            ("public-wallet-label-review", gansar_v2.ViewInput, gansar_v2.wallet_labels),
            ("verified-contract-intelligence", gansar_v2.ViewInput, gansar_v2.contract_metadata),
            ("wallet-activity-paths", gansar_v2.ViewInput, gansar_v2.wallet_paths),
            ("blockchain-graph-investigation", gansar_v2.ViewInput, gansar_v2.wallet_graph),
            ("multi-chain-address-research", gansar_v2.MultiChainInput, gansar_v2.multi_chain),
            ("ens-forward-resolution", gansar_v2.ENSInput, gansar_v2.ens_record),
            ("ton-nft-ownership-evidence", gansar_v2.NFTInput, gansar_v2.nft_item),
        )
    },
}


async def _collect(
    client: httpx.AsyncClient,
    step: Step,
    entity: Entity,
    values: Model,
    parent_evidence_id: str | None,
) -> tuple[Collection, ProviderOutcome]:
    try:
        async with asyncio.timeout(step.timeout_seconds):
            context = Context(client, step.provider, entity, parent_evidence_id=parent_evidence_id)
            batch = await step.adapter(context, values)
    except ProviderError as error:
        return Collection(), ProviderOutcome(
            provider=step.provider,
            state="error",
            code=error.code,
            http_status=error.status,
            retry_after=error.retry_after,
        )
    except TimeoutError:
        return Collection(), ProviderOutcome(provider=step.provider, state="error", code="timeout")
    except (ValueError, TypeError, KeyError, OverflowError):
        return Collection(), ProviderOutcome(
            provider=step.provider,
            state="error",
            code="invalid-response",
        )
    state = "partial" if batch.partial else ("ok" if batch.findings else "empty")
    return batch, ProviderOutcome(
        provider=step.provider,
        state=state,
        next_offset=batch.next_offset,
        reference=batch.reference,
    )


async def execute(
    client: httpx.AsyncClient,
    skill: str,
    values: dict[str, Any],
    case: str,
    *,
    parent_evidence_id: str | None = None,
) -> RunResult:
    case = TypeAdapter(CaseName).validate_python(case)
    workflow = WORKFLOWS[skill]
    inputs = workflow.inputs.model_validate(values)
    entity = inputs.entity()
    steps = workflow.steps
    batches: list[tuple[Collection, ProviderOutcome]] = []
    if workflow.required_first:
        first = await _collect(client, steps[0], entity, inputs, parent_evidence_id)
        batches.append(first)
        steps = steps[1:]
        if first[1].state != "ok":
            batches.extend(
                (
                    Collection(),
                    ProviderOutcome(
                        provider=step.provider,
                        state="skipped",
                        code="organization-unconfirmed",
                    ),
                )
                for step in steps
            )
            steps = ()
    batches.extend(
        await asyncio.gather(
            *(_collect(client, step, entity, inputs, parent_evidence_id) for step in steps)
        )
    )
    findings = {item.id: item for batch, _ in batches for item in batch.findings}
    return RunResult(
        run_id=uuid4().hex,
        case=case,
        skill=skill,
        entity=entity,
        findings=list(findings.values()),
        relationships=[edge for batch, _ in batches for edge in batch.relationships],
        outcomes=[outcome for _, outcome in batches],
        parent_evidence_id=parent_evidence_id,
    )


def new_client() -> httpx.AsyncClient:
    return httpx.AsyncClient(
        timeout=httpx.Timeout(12, connect=5),
        limits=httpx.Limits(max_connections=8, max_keepalive_connections=4),
        headers={"user-agent": "Vibe-OSINT/0.1"},
    )
