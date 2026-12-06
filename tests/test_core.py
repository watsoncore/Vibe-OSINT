import json
import sqlite3
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import httpx
import pytest
import yaml
from pydantic import ValidationError

from vibe_osint import llm
from vibe_osint.adapters.base import Context
from vibe_osint.catalog import data_root, lint, skills
from vibe_osint.cli import main
from vibe_osint.evidence import Entity, ProviderOutcome, Relationship, RunResult
from vibe_osint.http import ProviderError
from vibe_osint.inputs import BitcoinInput, DomainInput, IPInput
from vibe_osint.ledger import Ledger
from vibe_osint.reporting import case_report, markdown


async def sample_run(*, case="local", skill="github-release-history", provider="github"):
    root = Entity(type="github-repository", value="psf/requests")
    release = Entity(type="github-release", value="psf/requests@v2.34.2")
    async with httpx.AsyncClient() as client:
        item = Context(client, provider, root).observation(
            "https://github.com/psf/requests/releases/tag/v2.34.2",
            "Published release <b>label</b>",
            excerpt="[malicious](https://example.com/)",
            entity=release,
        )
    edge = Relationship(
        subject=root,
        predicate="published-release",
        object=release,
        evidence_ids=[item.id],
    )
    return RunResult(
        run_id=uuid4().hex,
        case=case,
        entity=root,
        skill=skill,
        findings=[item],
        relationships=[edge],
        outcomes=[ProviderOutcome(provider=provider, state="ok")],
    )


def test_catalog_paths_and_schemas():
    assert not lint()
    assert len(skills()) >= 500


def test_agent_config_syntax():
    directory = data_root() / "integrations"
    codex = tomllib.loads((directory / "codex/config.toml").read_text("utf-8"))
    hermes = yaml.safe_load((directory / "hermes/config.yaml").read_text("utf-8"))
    claude = json.loads((directory / "claude-code/mcp.json").read_text("utf-8"))
    assert set(codex["mcp_servers"]) == set(hermes["mcp_servers"]) == {"vibe_osint", "vibe_gansar"}
    assert set(claude["mcpServers"]) == {"vibe-osint", "vibe-gansar"}


@pytest.mark.parametrize(
    ("validator", "value"),
    [
        (DomainInput, "https://example.com"),
        (DomainInput, "example..com"),
        (IPInput, "localhost"),
        (IPInput, "127.0.0.1"),
        (IPInput, "224.0.0.1"),
        (BitcoinInput, "bC1qw508d6qejxtdg4y5r3zarvary0c5xw7kv8f3t4"),
    ],
)
def test_invalid_inputs(validator, value):
    with pytest.raises(ValidationError):
        validator(value=value)


async def test_sqlite_deduplicates_evidence_and_preserves_audit(tmp_path):
    ledger = Ledger(tmp_path / "ledger.sqlite3")
    first, second = await sample_run(), await sample_run()
    assert first.findings[0].id == second.findings[0].id
    with ThreadPoolExecutor(2) as pool:
        list(pool.map(ledger.record, [first, second]))
    with pytest.raises(sqlite3.IntegrityError):
        ledger.record(first)
    assert len(ledger.findings("local")) == len(case_report(ledger, "local")["findings"]) == 1
    assert len(ledger.runs("local")) == 2
    assert not ledger.findings("different")
    report = case_report(ledger, "local")
    assert len(report["graph"]["nodes"]) == 2
    assert report["graph"]["edges"][0]["evidence_ids"] == [first.findings[0].id]
    formatted = markdown(report)
    assert "malicious" in formatted and "[malicious](" not in formatted and "<b>" not in formatted


async def test_projected_mcp_report_excludes_subscription_runs(tmp_path):
    ledger = Ledger(tmp_path / "ledger.sqlite3")
    ledger.record(await sample_run())
    ledger.record(await sample_run(skill="leak-exposure-audit", provider="hibp-subscription"))
    assert case_report(ledger, "local")["run_count"] == 2
    assert case_report(ledger, "local", public_only=True)["run_count"] == 1


def test_cli_records_missing_key_and_exports(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("VIBE_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("TGSTAT_API_TOKEN", raising=False)
    assert main(["run", "telegram-mention-research", "OpenStreetMap", "--case", "example"]) == 2
    captured = json.loads(capsys.readouterr().out)
    assert captured["outcomes"][0]["code"] == "missing-api-key"
    target = tmp_path / "report.md"
    assert main(["report", "example", "--format", "markdown", "--output", str(target)]) == 0
    assert "tgstat (error)" in target.read_text("utf-8")


def test_cli_validation_does_not_echo_input(tmp_path, monkeypatch, capsys):
    monkeypatch.setenv("VIBE_DATA_DIR", str(tmp_path))
    assert main(["run", "domain-intelligence", "https://sensitive-input.example"]) == 2
    captured = capsys.readouterr()
    assert "sensitive-input" not in captured.err
    assert not Ledger().path.exists()


async def test_cli_comparison_and_case_scoped_pivot(tmp_path, monkeypatch, capsys):
    import asyncio

    monkeypatch.setenv("VIBE_DATA_DIR", str(tmp_path))
    monkeypatch.delenv("TGSTAT_API_TOKEN", raising=False)
    first = await sample_run()
    item = first.findings[0]
    Ledger().record(first)
    result = await asyncio.to_thread(main, ["compare", "local", item.id, item.id])
    assert result == 0
    assert json.loads(capsys.readouterr().out)["status"] == "shared-source"
    args = ["run", "telegram-mention-research", "OpenStreetMap", "--from-evidence", item.id]
    assert await asyncio.to_thread(main, [*args, "--case", "wrong-case"]) == 2
    assert not Ledger().runs("wrong-case")
    capsys.readouterr()
    assert await asyncio.to_thread(main, [*args, "--case", "local"]) == 2
    child = json.loads(capsys.readouterr().out)
    assert child["parent_evidence_id"] == item.id
    assert case_report(Ledger(), "local")["runs"][-1]["parent_evidence_id"] == item.id


async def test_llm_tool_call_checks_function_and_arguments(monkeypatch):
    async def completion(messages, tools):
        assert tools[0]["function"]["name"] == "check_value"
        return {
            "tool_calls": [
                {
                    "function": {
                        "name": "check_value",
                        "arguments": '{"value":"vibe-osint"}',
                    }
                }
            ]
        }

    monkeypatch.setattr(llm, "_completion", completion)
    assert await llm.capability_check()


async def test_llm_requires_known_citations(monkeypatch):
    run = await sample_run()
    finding = run.findings[0]
    cited = finding.id

    async def completion(messages, *, response_schema):
        assert "proposals" in response_schema["properties"]
        supplied = json.loads(messages[-1]["content"])
        assert supplied[0]["id"] == finding.id
        return {
            "content": json.dumps(
                {
                    "proposals": [
                        {
                            "action": "check-date",
                            "question": "When was the release published?",
                            "evidence_ids": [cited],
                        }
                    ]
                }
            )
        }

    monkeypatch.setattr(llm, "_completion", completion)
    assert (await llm.suggest([finding])).proposals[0].evidence_ids == [finding.id]
    cited = "ev-" + "0" * 24
    with pytest.raises(ProviderError, match="uncited-model-proposal"):
        await llm.suggest([finding])


def test_utf8_json_subprocess(tmp_path, monkeypatch):
    import subprocess

    monkeypatch.setenv("PYTHONIOENCODING", "cp1252")
    completed = subprocess.run(
        [sys.executable, "-m", "vibe_osint", "skills"],
        capture_output=True,
        check=True,
        cwd=Path(tmp_path),
    )
    items = json.loads(completed.stdout)
    assert any("Хронология" in item["name"] for item in items)
