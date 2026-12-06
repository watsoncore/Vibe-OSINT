import asyncio
import sys
from datetime import UTC, datetime
from types import SimpleNamespace

import httpx
import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from vibe_osint import gansar_api, gansar_mcp

ADDRESS = "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"


def mock_report():
    return SimpleNamespace(
        bitcoin={"balance_sats": 912, "tx_count": 3},
        warnings=[],
        errors=[],
        transactions=[
            SimpleNamespace(
                tx_hash=f"{day:064x}",
                timestamp=datetime(2026, 5, day, tzinfo=UTC),
                direction="out",
                raw={"confirmed": True, "api_token": "do-not-export"},
                inputs=[{"target": True, "value_sats": 1000}],
                outputs=[{"target": True, "value_sats": 300}],
            )
            for day in (1, 2, 3)
        ],
    )


@pytest.fixture
def gansar_source(monkeypatch):
    class Source:
        def __init__(self, timeout_seconds):
            assert timeout_seconds == 6

        async def fetch(self, address):
            assert address == ADDRESS
            return mock_report()

    monkeypatch.setattr(
        gansar_api,
        "_gansar",
        lambda: (
            lambda chain, address: address if address == ADDRESS and chain == "btc" else None,
            Source,
        ),
    )


async def test_rest_health_schema_and_private_fields(gansar_source):
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=gansar_api.api),
        base_url="http://127.0.0.1",
    ) as client:
        assert (await client.get("/health")).json() == {"status": "ready"}
        assert (await client.get("/v1/chains")).json() == {"chains": ["btc"]}
        summary = await client.get(f"/v1/bitcoin/addresses/{ADDRESS}")
        assert summary.json()["balance_sats"] == 912
        response = await client.get(
            f"/v1/bitcoin/addresses/{ADDRESS}/transactions?limit=1&offset=1"
        )
        page = response.json()
        assert page["transactions"][0]["txid"] == f"{2:064x}"
        assert page["transactions"][0]["net_sats"] == -700
        assert page["next_offset"] == 2 and "do-not-export" not in response.text
        invalid = await client.get(f"/v1/bitcoin/addresses/{ADDRESS}/transactions?limit=100")
        assert invalid.status_code == 422 and invalid.json() == {"code": "invalid-request"}
        assert (await client.get("/v1/bitcoin/addresses/invalid")).status_code == 422
        paths = (await client.get("/openapi.json")).json()["paths"]
        assert {
            operation["operationId"] for path in paths.values() for operation in path.values()
        } == {
            "gansar_health",
            "gansar_get_supported_chains",
            "gansar_analyze_address",
            "gansar_get_transactions",
        }


async def test_rest_error_response_has_no_raw_exception(monkeypatch):
    async def unavailable(_):
        raise gansar_api.GansarError(504, "upstream-timeout")

    monkeypatch.setattr(gansar_api, "address_report", unavailable)
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=gansar_api.api),
        base_url="http://127.0.0.1",
    ) as client:
        outcome = await client.get(f"/v1/bitcoin/addresses/{ADDRESS}")
    assert outcome.status_code == 504
    assert outcome.json() == {"code": "upstream-timeout"}


async def test_gansar_mcp_tools_call_rest(gansar_source, monkeypatch):
    monkeypatch.setattr(
        gansar_mcp,
        "new_client",
        lambda: httpx.AsyncClient(
            transport=httpx.ASGITransport(app=gansar_api.api),
            base_url="http://127.0.0.1:8765",
        ),
    )
    assert (await gansar_mcp.gansar_get_supported_chains()).chains == ["btc"]
    assert (await gansar_mcp.gansar_analyze_address(ADDRESS)).balance_sats == 912
    assert len((await gansar_mcp.gansar_get_transactions(ADDRESS, limit=1)).transactions) == 1


async def test_core_mcp_stdio(tmp_path):
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "vibe_osint.mcp_server"],
        env={"VIBE_DATA_DIR": str(tmp_path), "TGSTAT_API_TOKEN": ""},
    )
    async with (
        asyncio.timeout(15),
        stdio_client(params) as (read, write),
        ClientSession(read, write) as session,
    ):
        await session.initialize()
        tools = {item.name: item for item in (await session.list_tools()).tools}
        assert set(tools) == {
            "list_public_skills",
            "discover_components",
            "read_public_skill",
            "run_public_research",
            "get_case_report",
            "research_public_address",
        }
        assert "properties" in tools["run_public_research"].inputSchema
        listed = await session.call_tool("list_public_skills")
        assert not listed.isError and "leak-exposure-audit" not in listed.model_dump_json()
        methods = await session.call_tool(
            "discover_components",
            arguments={
                "kind": "skills",
                "implementation": "instrumental",
                "limit": 1,
            },
        )
        assert not methods.isError and methods.structuredContent["next_offset"] == 1
        method_id = methods.structuredContent["entries"][0]["id"]
        details = await session.call_tool("read_public_skill", arguments={"skill": method_id})
        assert not details.isError and "Pivoting" in details.model_dump_json()
        run = await session.call_tool(
            "run_public_research",
            arguments={
                "skill": "telegram-mention-research",
                "inputs": {"value": "OpenStreetMap"},
                "case": "test",
            },
        )
        assert not run.isError and run.structuredContent["outcomes"][0]["code"] == "missing-api-key"
        report = await session.call_tool("get_case_report", arguments={"case": "test"})
        assert not report.isError and report.structuredContent["run_count"] == 1
        assert report.structuredContent["findings"] == []
        invalid = await session.call_tool("get_case_report", arguments={"case": "../secret"})
        assert invalid.isError


async def test_gansar_mcp_stdio_tool_schemas_and_failure():
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "vibe_osint.gansar_mcp"],
        env={"VIBE_GANSAR_API_URL": "bad-token-in-url"},
    )
    async with (
        asyncio.timeout(15),
        stdio_client(params) as (read, write),
        ClientSession(read, write) as session,
    ):
        await session.initialize()
        tools = {item.name: item for item in (await session.list_tools()).tools}
        assert set(tools) == {
            "gansar_get_supported_chains",
            "gansar_analyze_address",
            "gansar_get_transactions",
            "gansar_capabilities",
            "gansar_investigate_address",
            "gansar_investigation",
            "gansar_investigation_section",
            "gansar_resolve_ens",
            "gansar_investigate_ton_nft",
            "gansar_start_batch",
            "gansar_batch_status",
            "gansar_resume_investigation",
            "gansar_export_snapshot",
        }
        assert "address" in tools["gansar_get_transactions"].inputSchema["properties"]
        result = await session.call_tool("gansar_get_supported_chains")
        assert result.isError and "bad-token-in-url" not in result.model_dump_json()
