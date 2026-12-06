import httpx
import pytest

from vibe_osint.workflows import execute

REPO = "https://github.com/psf/requests"
ADDRESS = "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"


async def run(skill, values, handler):
    async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
        return await execute(client, skill, values, "test")


async def test_github_release_pagination_and_publication():
    def handler(request):
        if request.url.path == "/repos/psf/requests":
            return httpx.Response(
                200,
                json={
                    "full_name": "psf/requests",
                    "private": False,
                    "html_url": REPO,
                },
            )
        assert request.url.path == "/repos/psf/requests/releases"
        assert request.url.params == httpx.QueryParams(per_page=2, page=3)
        return httpx.Response(
            200,
            json=[
                {
                    "tag_name": "v1",
                    "html_url": f"{REPO}/releases/tag/v1",
                    "draft": False,
                    "published_at": "2026-03-20T12:00:00Z",
                },
                {"tag_name": "next", "draft": True},
            ],
        )

    outcome = await run(
        "github-release-history", {"value": "psf/requests", "limit": 2, "page": 3}, handler
    )
    assert outcome.outcomes[0].state == "ok"
    assert len(outcome.findings) == len(outcome.relationships) == 1
    assert outcome.findings[0].entity.value == "psf/requests@v1"
    assert outcome.findings[0].published_at.year == 2026
    assert outcome.relationships[0].evidence_ids == [outcome.findings[0].id]


async def test_github_token_does_not_make_private_repos_public(monkeypatch):
    monkeypatch.setenv("VIBE_GITHUB_TOKEN", "test-token")

    def handler(request):
        assert request.headers["authorization"] == "Bearer test-token"
        return httpx.Response(200, json={"private": True, "description": "private text"})

    outcome = await run("github-repository-record", {"value": "psf/requests"}, handler)
    assert outcome.outcomes[0].code == "nonpublic-result"
    assert not outcome.findings
    assert "private text" not in outcome.model_dump_json()


async def test_project_search_treats_provider_outcomes_independently(monkeypatch):
    monkeypatch.delenv("BRAVE_API_KEY", raising=False)

    def handler(request):
        assert request.url.host == "api.github.com"
        assert request.url.params["q"] == '"OpenStreetMap" in:name,description is:public'
        return httpx.Response(
            200,
            json={
                "items": [
                    {
                        "full_name": "osm/project",
                        "html_url": "https://github.com/osm/project",
                        "private": False,
                        "description": "🗺️ Public map",
                    },
                ],
                "incomplete_results": True,
            },
        )

    outcome = await run("project-web-mentions", {"value": "OpenStreetMap"}, handler)
    assert [(item.provider, item.state) for item in outcome.outcomes] == [
        ("brave-search", "error"),
        ("github", "partial"),
    ]
    assert outcome.outcomes[0].code == "missing-api-key"
    assert outcome.findings[0].verification_status == "indexed_excerpt"


async def test_organization_mentions_require_public_github_identity(monkeypatch):
    monkeypatch.setenv("VIBE_GITHUB_TOKEN", "test-token")
    monkeypatch.setenv("BRAVE_API_KEY", "synthetic-token")
    monkeypatch.setenv("TGSTAT_API_TOKEN", "synthetic-token")
    requests = []

    def handler(request):
        requests.append(request.url.host)
        if request.url.host == "api.github.com":
            assert request.url.path == "/orgs/python"
            assert "authorization" not in request.headers
            return httpx.Response(
                200,
                json={
                    "login": "python",
                    "type": "Organization",
                    "name": "Python",
                    "billing_email": "private@example.com",
                },
            )
        if request.url.host == "api.search.brave.com":
            return httpx.Response(200, json={"web": {"results": []}})
        return httpx.Response(200, json={"status": "ok", "response": {"items": []}})

    output = await run("username-mention-research", {"value": "python"}, handler)
    assert requests[0] == "api.github.com" and len(requests) == 3
    assert [item.state for item in output.outcomes] == ["ok", "empty", "empty"]
    assert output.findings[0].entity.type == "github-organization"
    assert "private@example.com" not in output.model_dump_json()


async def test_organization_lookup_failure_skips_other_providers(monkeypatch):
    monkeypatch.setenv("BRAVE_API_KEY", "synthetic-token")
    monkeypatch.setenv("TGSTAT_API_TOKEN", "synthetic-token")

    def handler(request):
        assert request.url.host == "api.github.com"
        return httpx.Response(404)

    output = await run("username-mention-research", {"value": "python"}, handler)
    assert [item.state for item in output.outcomes] == ["error", "skipped", "skipped"]
    assert not output.findings


async def test_brave_web_indexes_short_snippets(monkeypatch):
    monkeypatch.setenv("BRAVE_API_KEY", "synthetic-token")

    def handler(request):
        if request.url.host == "api.github.com":
            return httpx.Response(200, json={"items": []})
        assert request.headers["x-subscription-token"] == "synthetic-token"
        assert request.url.path == "/res/v1/web/search"
        return httpx.Response(
            200,
            json={
                "web": {
                    "results": [
                        {
                            "url": "https://example.com/public",
                            "title": "Open map",
                            "description": "Official <b>project</b>",
                        },
                    ]
                }
            },
        )

    output = await run("project-web-mentions", {"value": "Open map"}, handler)
    assert output.findings[0].excerpt == "Official project"
    assert output.outcomes[1].state == "empty"


async def test_brave_context_drops_invalid_source_urls(monkeypatch):
    monkeypatch.setenv("BRAVE_API_KEY", "synthetic-token")

    def handler(request):
        assert request.url.path == "/res/v1/llm/context"
        assert request.url.params["maximum_number_of_tokens"] == "2048"
        return httpx.Response(
            200,
            json={
                "grounding": {
                    "generic": [
                        {"url": "https://example.com/", "title": "Map", "snippets": ["Road data"]},
                        {
                            "url": "javascript:alert(1)",
                            "title": "Other",
                            "snippets": ["Invalid source"],
                        },
                    ]
                }
            },
        )

    output = await run("project-context-excerpts", {"value": "OpenStreetMap"}, handler)
    assert output.outcomes[0].state == "partial"
    assert [finding.excerpt for finding in output.findings] == ["Road data"]


async def test_tgstat_offsets_and_promotion_of_public_posts_only(monkeypatch):
    monkeypatch.setenv("TGSTAT_API_TOKEN", "synthetic-token")

    def handler(request):
        assert request.url.params["token"] == "synthetic-token"
        assert request.url.params["offset"] == "3"
        assert request.url.params["hideDeleted"] == "1"
        return httpx.Response(
            200,
            json={
                "status": "ok",
                "response": {
                    "items": [
                        {
                            "link": "t.me/osm_channel/432",
                            "date": 1767225600,
                            "text": "Map release",
                            "id": 42,
                        },
                        {"link": "t.me/c/12345/432", "text": "Private text"},
                        {"link": "t.me/osm_channel/433", "text": "Deleted text", "is_deleted": 1},
                    ]
                },
            },
        )

    output = await run(
        "telegram-mention-research", {"value": "OpenStreetMap", "offset": 3}, handler
    )
    assert [finding.source_url for finding in output.findings] == ["https://t.me/osm_channel/432"]
    assert output.findings[0].published_at.year == 2026
    assert "synthetic-token" not in output.model_dump_json()


@pytest.mark.parametrize(
    ("status", "code"),
    [
        (401, "unauthorized"),
        (403, "forbidden"),
        (404, "not-found"),
        (422, "invalid-request"),
        (429, "rate-limited"),
        (503, "upstream-error"),
    ],
)
async def test_provider_http_errors_do_not_echo_keys_or_body(monkeypatch, status, code):
    monkeypatch.setenv("TGSTAT_API_TOKEN", "synthetic-token")

    def handler(request):
        return httpx.Response(status, content=request.url.raw_path, headers={"Retry-After": "9"})

    output = await run("telegram-mention-research", {"value": "OpenStreetMap"}, handler)
    assert output.outcomes[0].code == code
    assert output.outcomes[0].retry_after == 9
    assert "synthetic-token" not in output.model_dump_json()
    assert not output.findings


async def test_tgstat_json_failure_is_an_error(monkeypatch):
    monkeypatch.setenv("TGSTAT_API_TOKEN", "synthetic-token")
    output = await run(
        "telegram-mention-research",
        {"value": "OpenStreetMap"},
        lambda _: httpx.Response(200, json={"status": "error"}),
    )
    assert output.outcomes[0].code == "provider-rejected"


async def test_request_timeout_is_distinct_from_empty():
    def handler(request):
        raise httpx.ReadTimeout("upstream timeout", request=request)

    output = await run("github-repository-record", {"value": "psf/requests"}, handler)
    assert output.outcomes[0].code == "timeout"


async def test_provider_body_limit():
    output = await run(
        "github-repository-record",
        {"value": "psf/requests"},
        lambda _: httpx.Response(200, content=b" " * 2_000_001),
    )
    assert output.outcomes[0].code == "response-too-large"


async def test_rdap_bootstrap_and_contact_projection():
    def handler(request):
        if request.url.host == "data.iana.org":
            return httpx.Response(200, json={"services": [[["com"], ["https://rdap.example/"]]]})
        assert request.url.path == "/domain/example.com"
        return httpx.Response(
            200,
            json={
                "objectClassName": "domain",
                "ldhName": "EXAMPLE.COM",
                "status": ["active"],
                "entities": [{"email": "sensitive@example.com"}],
                "events": [{"eventAction": "registration", "eventDate": "1995-08-14T04:00:00Z"}],
            },
        )

    output = await run("domain-intelligence", {"value": "EXAMPLE.COM."}, handler)
    assert output.findings[0].metadata["registry_status"] == ["active"]
    assert "sensitive@example.com" not in output.model_dump_json()


async def test_ripe_validates_prefix_before_creating_graph_edges():
    output = await run(
        "ip-intelligence",
        {"value": "1.1.1.1"},
        lambda _: httpx.Response(
            200, json={"data": {"prefix": "1.1.1.0/24", "asns": ["13335", 13335]}}
        ),
    )
    assert output.findings[0].metadata["origin_asns"] == [13335]
    assert [edge.predicate for edge in output.relationships] == ["covered-by", "announced-by"]
    wrong = await run(
        "ip-intelligence",
        {"value": "1.1.1.1"},
        lambda _: httpx.Response(200, json={"data": {"prefix": "8.8.8.0/24", "asns": ["15169"]}}),
    )
    assert wrong.outcomes[0].code == "invalid-response"
    assert not wrong.relationships


async def test_gleif_exact_lei_and_checksum():
    lei = "H7FNTJ4851HG0EXQ1Z70"

    def handler(request):
        assert request.url.path.endswith(lei)
        return httpx.Response(
            200,
            json={
                "data": {
                    "attributes": {
                        "lei": lei,
                        "entity": {"legalName": {"name": "LLOYDS BANK PLC"}, "jurisdiction": "GB"},
                        "registration": {"status": "ISSUED"},
                    }
                }
            },
        )

    output = await run("legal-entity-identifier", {"value": lei.lower()}, handler)
    assert output.relationships[0].object.value == "LLOYDS BANK PLC"
    assert output.findings[0].metadata["registration_status"] == "ISSUED"


async def test_hibp_verified_domain_returns_only_selected_aggregate(monkeypatch):
    monkeypatch.setenv("VIBE_HIBP_API_KEY", "sentinel-key")

    def handler(request):
        assert request.headers["hibp-api-key"] == "sentinel-key"
        assert request.url.path == "/api/v3/subscribedDomains"
        return httpx.Response(
            200,
            json=[
                {"DomainName": "other.example.com", "PwnCount": 11},
                {"DomainName": "example.com", "PwnCount": 7, "Account": "ignore@example.com"},
            ],
        )

    output = await run("leak-exposure-audit", {"value": "example.com"}, handler)
    assert output.findings[0].metadata == {"affected_count": 7}
    encoded = output.model_dump_json()
    assert all(value not in encoded for value in ("sentinel-key", "other.", "ignore@"))
    other = await run("leak-exposure-audit", {"value": "example.net"}, handler)
    assert other.outcomes[0].code == "domain-not-subscribed"


async def test_hibp_catalog_separates_incident_and_publication_dates():
    def handler(request):
        assert request.url.path == "/api/v3/latestBreach"
        return httpx.Response(
            200,
            json={
                "Name": "PublicIncident",
                "AddedDate": "2026-09-10T12:10:22Z",
                "BreachDate": "2025-08-09",
                "DataClasses": ["Email addresses"],
            },
        )

    output = await run("latest-public-breach", {}, handler)
    assert output.findings[0].published_at.year == 2026
    assert output.findings[0].metadata["breach_date"] == "2025-08-09"


async def test_gansar_transaction_page_normalization(monkeypatch):
    monkeypatch.setenv("VIBE_GANSAR_API_URL", "http://127.0.0.1:8765")

    def handler(request):
        assert request.url.params == httpx.QueryParams(limit=5, offset=0)
        return httpx.Response(
            200,
            json={
                "chain": "btc",
                "address": ADDRESS,
                "partial": True,
                "offset": 0,
                "next_offset": 5,
                "transactions": [
                    {
                        "txid": "a" * 64,
                        "source_url": "https://mempool.space/tx/" + "a" * 64,
                        "confirmed": True,
                        "timestamp": "2026-01-01T10:00:00Z",
                        "direction": "out",
                        "net_sats": -4200,
                    }
                ],
            },
        )

    output = await run("bitcoin-transaction-history", {"value": ADDRESS}, handler)
    assert output.outcomes[0].state == "partial"
    assert output.outcomes[0].next_offset == 5
    assert output.findings[0].metadata["net_sats"] == -4200
    assert output.relationships[0].predicate == "appears-in-transaction"
