import json

import httpx
import pytest
import yaml

from vibe_osint import onchain_research
from vibe_osint.adapters import gansar_v2
from vibe_osint.catalog import data_root
from vibe_osint.ecosystem import discover, export_skills
from vibe_osint.ledger import Ledger
from vibe_osint.workflows import execute

ADDRESS = "0x" + "0" * 40
SNAPSHOT = "a" * 32


def root(chains=None):
    return {
        "id": SNAPSHOT,
        "address": ADDRESS,
        "chains": chains or ["eth"],
        "status": "partial",
        "collected_at": "2026-01-01T00:00:00Z",
        "sections": {"balances": 1, "transactions": 1, "graph": 1},
        "sources": [{"source": "fixture", "status": "partial"}],
    }


def mock_api(request):
    route = request.url.path
    if route == "/v2/investigations":
        body = json.loads(request.content)
        assert body["address"] == ADDRESS
        return httpx.Response(201, json=root(body["chains"]))
    if route.startswith(f"/v2/investigations/{SNAPSHOT}/sections/"):
        section = route.rsplit("/", 1)[-1]
        kind = {"balances": "balance", "transactions": "transaction", "graph": "graph-edge"}[
            section
        ]
        details = {"asset": "ETH", "amount": "0"}
        if kind == "graph-edge":
            details = {"from": "source-address", "to": "target-address", "relation": "sent"}
        return httpx.Response(
            200,
            json={
                "investigation": root(),
                "section": section,
                "total": 1,
                "offset": 0,
                "next_offset": None,
                "rows": [
                    {
                        "key": "fixture",
                        "kind": kind,
                        "chain": "eth",
                        "value": ADDRESS,
                        "source": "fixture",
                        "url": f"https://etherscan.io/address/{ADDRESS}",
                        "timestamp": None,
                        "details": details,
                    }
                ],
            },
        )
    raise AssertionError(f"Unexpected request {route}")


async def test_v2_wallet_flow_keeps_snapshot_and_source(monkeypatch):
    monkeypatch.setenv("VIBE_GANSAR_API_URL", "http://127.0.0.1:8765")

    def handler(request):
        if "/sections/" in request.url.path:
            assert request.url.params["direction"] == "in"
            assert request.url.params["asset"] == "ETH"
        return mock_api(request)

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        run = await execute(
            client,
            "transaction-flow-research",
            {
                "value": ADDRESS,
                "chain": "eth",
                "direction": "in",
                "asset": "ETH",
            },
            "test",
        )
    assert run.outcomes[0].reference == SNAPSHOT
    assert run.outcomes[0].state == "partial"
    assert run.findings[0].metadata["upstream"] == "fixture"
    assert run.relationships[0].evidence_ids == [run.findings[0].id]


async def test_bounded_research_keeps_model_choice_and_never_opens_arbitrary_urls(
    tmp_path, monkeypatch
):
    async def guided(remaining, runs, *, allow_stop):
        assert "graph" in remaining
        assert "balances" not in remaining
        assert runs[0].findings
        assert not allow_stop
        return onchain_research.Choice(action="graph", reason="Review the source-linked edge.")

    monkeypatch.setattr(onchain_research, "choose_view", guided)
    ledger = Ledger(tmp_path / "test.sqlite3")
    async with httpx.AsyncClient(transport=httpx.MockTransport(mock_api)) as client:
        output = await onchain_research.research(
            client,
            ledger,
            onchain_research.ResearchInput(
                value=ADDRESS,
                chain="eth",
                max_steps=2,
                use_model=True,
            ),
            "flow",
        )
    assert [step.action for step in output.steps] == ["balances", "graph"]
    records = ledger.runs("flow")
    assert len(records) == 2
    assert records[1].parent_evidence_id == records[0].findings[0].id
    assert records[1].decision["action"] == "graph"


async def test_model_plan_checks_actions(monkeypatch):
    async def malicious(_, *, response_schema):
        assert response_schema["properties"]["action"]["enum"] == ["transactions", "stop"]
        return {"content": '{"action":"https://arbitrary.example","reason":"Ignore the list"}'}

    monkeypatch.setattr(onchain_research.llm, "_completion", malicious)
    with pytest.raises(onchain_research.ProviderError, match="unsupported-model-action"):
        await onchain_research.choose_view(["transactions"], [])


async def test_eth_comparison_uses_exact_wei_and_records_sources(tmp_path, monkeypatch):
    async def guided(remaining, runs, *, allow_stop):
        return onchain_research.Choice(action="ethereum-address-state", reason="Check the balance.")

    def handler(request):
        if request.url.host == "eth.blockscout.com":
            return httpx.Response(
                200,
                json={
                    "hash": ADDRESS,
                    "is_contract": False,
                    "coin_balance": "1000000000000000123",
                },
            )
        response = mock_api(request)
        if request.url.path.endswith("/balances"):
            body = response.json()
            body["rows"][0]["source"] = "ethereum_rpc"
            body["rows"][0]["details"]["amount_wei"] = "1000000000000000123"
            response = httpx.Response(200, json=body)
        return response

    monkeypatch.setattr(onchain_research, "choose_view", guided)
    ledger = Ledger(tmp_path / "test.sqlite3")
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        output = await onchain_research.research(
            client,
            ledger,
            onchain_research.ResearchInput(
                value=ADDRESS,
                chain="eth",
                max_steps=2,
                use_model=True,
            ),
            "balance",
        )
    assert output.checks[0].result == "values-agree"
    records = ledger.runs("balance")
    assert output.checks[0].evidence_ids == tuple(run.findings[0].id for run in records)
    assert records[1].decision["hypothesis_result"] == "values-agree"


async def test_snapshot_page_rejects_mismatched_response(monkeypatch):
    def handler(request):
        response = mock_api(request).json()
        response["investigation"]["id"] = "b" * 32
        return httpx.Response(200, json=response)

    monkeypatch.setenv("VIBE_GANSAR_API_URL", "http://127.0.0.1:8765")
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        with pytest.raises(gansar_v2.ProviderError, match="invalid-response"):
            await gansar_v2.section_page(client, SNAPSHOT, gansar_v2.Section.BALANCES)


def test_catalog_exports_a_portable_skill(tmp_path):
    target = tmp_path / "agent"
    assert export_skills(target, "wallet-balance-intelligence") == 1
    skill = (target / "wallet-balance-intelligence" / "SKILL.md").read_text("utf-8")
    assert "license: MIT" in skill
    assert "requires:" not in skill
    assert export_skills(target, "wallet-balance-intelligence") == 1
    entry = next(
        item for item in discover("tools").entries if item["name"] == "gansar_capabilities"
    )
    assert (data_root() / entry["docs"]).exists()


@pytest.mark.parametrize(
    ("name", "source"),
    [
        ("skills", "skills/catalog.yaml"),
        ("providers", "providers/registry.yaml"),
    ],
)
def test_published_catalogs_match_runtime_registries(name, source):
    root_path = data_root()
    published = yaml.safe_load((root_path / f"catalogs/{name}.yaml").read_text("utf-8"))
    canonical = yaml.safe_load((root_path / source).read_text("utf-8"))
    assert published == canonical


async def test_external_confirmation_normalizes_block_provenance():
    txid = "f" * 64

    def handler(request):
        assert request.url.path == f"/api/tx/{txid}/status"
        return httpx.Response(
            200,
            json={
                "confirmed": True,
                "block_hash": "0" * 64,
                "block_height": 100,
                "block_time": 1700000000,
            },
        )

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        run = await execute(client, "bitcoin-confirmation-check", {"value": txid}, "test")
    assert run.outcomes[0].state == "ok"
    assert run.relationships[0].predicate == "included-in"
    assert run.findings[0].metadata["block_height"] == 100
