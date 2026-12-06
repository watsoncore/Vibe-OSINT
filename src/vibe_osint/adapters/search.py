from __future__ import annotations

import os
import re
from urllib.parse import urlsplit

from pydantic import ValidationError

from ..evidence import Entity, Relationship
from ..http import ProviderError, as_dict, as_list, env_key, request_json
from ..inputs import (
    OrganizationHandleInput,
    ProjectInput,
    ReleasesInput,
    RepositoryInput,
    TelegramInput,
)
from .base import Collection, Context, required_text, text_excerpt, timestamp

GITHUB = "https://api.github.com"
BRAVE = "https://api.search.brave.com/res/v1"


def github_headers() -> dict:
    headers = {
        "accept": "application/vnd.github+json",
        "x-github-api-version": "2022-11-28",
    }
    token = os.getenv("VIBE_GITHUB_TOKEN", "").strip()
    if token:
        headers["authorization"] = f"Bearer {token}"
    return headers


async def github_repository(context: Context, data: RepositoryInput) -> Collection:
    row = as_dict(
        await request_json(
            context.client,
            f"{GITHUB}/repos/{data.value}",
            headers=github_headers(),
        )
    )
    if row.get("private") is not False or row.get("visibility", "public") != "public":
        raise ProviderError("nonpublic-result")
    name = required_text(row.get("full_name"), 140)
    license_id = as_dict(row.get("license") or {}).get("spdx_id")
    findings = [
        context.observation(
            required_text(row.get("html_url"), 2048),
            f"GitHub lists {name} as a public repository",
            excerpt=text_excerpt(row.get("description")),
            metadata={
                "archived": row.get("archived"),
                "fork": row.get("fork"),
                "default_branch": row.get("default_branch"),
                "spdx_id": license_id,
                "pushed_at": row.get("pushed_at"),
            },
            limitations=["Last push time is neither a release date nor proof of maintenance."],
        ),
    ]
    return Collection(findings)


async def github_organization(context: Context, data: OrganizationHandleInput) -> Collection:
    # Use the unauthenticated API view even when a GitHub token is configured.
    row = as_dict(
        await request_json(
            context.client,
            f"{GITHUB}/orgs/{data.value}",
            headers={"accept": "application/vnd.github+json", "x-github-api-version": "2022-11-28"},
        )
    )
    login = required_text(row.get("login"), 39)
    if row.get("type") != "Organization" or login.casefold() != data.value.casefold():
        raise ProviderError("organization-unconfirmed")
    return Collection(
        [
            context.observation(
                f"https://github.com/{login}",
                f"GitHub lists {login} as a public organization",
                excerpt=text_excerpt(row.get("description")),
                metadata={"login": login, "name": text_excerpt(row.get("name"))},
                limitations=["Search hits using the same handle may refer to a different project."],
            )
        ]
    )


async def github_releases(context: Context, data: ReleasesInput) -> Collection:
    await github_repository(context, data)
    rows = as_list(
        await request_json(
            context.client,
            f"{GITHUB}/repos/{data.value}/releases",
            headers=github_headers(),
            params={"per_page": data.limit, "page": data.page},
        )
    )
    collection = Collection()
    for row in map(as_dict, rows[: data.limit]):
        if row.get("draft") is not False:
            continue
        tag = required_text(row.get("tag_name"), 200)
        entity = Entity(type="github-release", value=f"{context.subject.value}@{tag}")
        finding = context.observation(
            required_text(row.get("html_url"), 2048),
            f"GitHub published release {tag}",
            entity=entity,
            published_at=timestamp(row.get("published_at")),
            metadata={"tag": tag, "prerelease": row.get("prerelease")},
            limitations=["A Git tag without a GitHub Release will not appear here."],
        )
        collection.findings.append(finding)
        collection.relationships.append(
            Relationship(
                subject=context.subject,
                predicate="published-release",
                object=entity,
                evidence_ids=[finding.id],
            )
        )
    return collection


async def github_project_search(context: Context, data: ProjectInput) -> Collection:
    result = as_dict(
        await request_json(
            context.client,
            f"{GITHUB}/search/repositories",
            headers=github_headers(),
            params={"q": f'"{data.value}" in:name,description is:public', "per_page": data.limit},
        )
    )
    collection = Collection(partial=result.get("incomplete_results") is True)
    for row in map(as_dict, as_list(result.get("items"))[: data.limit]):
        if row.get("private") is not False or row.get("visibility", "public") != "public":
            continue
        full_name = required_text(row.get("full_name"), 140)
        collection.findings.append(
            context.observation(
                required_text(row.get("html_url"), 2048),
                f"GitHub search returned the public repository {full_name}",
                excerpt=text_excerpt(row.get("description")),
                indexed=True,
                limitations=[
                    "A name match alone does not establish that this is the same project."
                ],
            )
        )
    return collection


async def brave_web(context: Context, data: ProjectInput) -> Collection:
    result = as_dict(
        await request_json(
            context.client,
            f"{BRAVE}/web/search",
            params={"q": f'"{data.value}"', "count": data.limit, "result_filter": "web"},
            headers={"x-subscription-token": env_key("BRAVE_API_KEY")},
        )
    )
    web = as_dict(result.get("web", {}))
    return _index_findings(context, as_list(web.get("results", [])), data.limit, extracted=False)


async def brave_context(context: Context, data: ProjectInput) -> Collection:
    result = as_dict(
        await request_json(
            context.client,
            f"{BRAVE}/llm/context",
            params={
                "q": f'"{data.value}"',
                "maximum_number_of_tokens": 2048,
                "maximum_number_of_urls": data.limit,
            },
            headers={"x-subscription-token": env_key("BRAVE_API_KEY")},
        )
    )
    grounding = as_dict(result.get("grounding"))
    return _index_findings(
        context,
        as_list(grounding.get("generic", [])),
        data.limit,
        extracted=True,
    )


def _index_findings(
    context: Context,
    rows: list,
    limit: int,
    *,
    extracted: bool,
) -> Collection:
    result = Collection()
    for row in map(as_dict, rows[:limit]):
        if extracted:
            passages = as_list(row.get("snippets", []))
            excerpt = " … ".join(text_excerpt(text, 230) for text in passages[:2]).strip(" …")
        else:
            excerpt = text_excerpt(row.get("description"))
        title = text_excerpt(row.get("title"), 180)
        if not title and not excerpt:
            continue
        try:
            finding = context.observation(
                required_text(row.get("url"), 2048),
                "Brave returned a search result" + (f" titled {title}" if title else ""),
                key=excerpt,
                excerpt=excerpt,
                indexed=True,
                limitations=["The source page has not been opened independently of the index."],
            )
        except ValidationError:
            result.partial = True
        else:
            result.findings.append(finding)
    return result


async def tgstat_search(context: Context, data: TelegramInput) -> Collection:
    result = as_dict(
        await request_json(
            context.client,
            "https://api.tgstat.ru/posts/search",
            params={
                "q": f'"{data.value}"',
                "token": env_key("TGSTAT_API_TOKEN"),
                "limit": data.limit,
                "offset": data.offset,
                "hideDeleted": 1,
            },
        )
    )
    if result.get("status") != "ok":
        raise ProviderError("provider-rejected")
    rows = as_list(as_dict(result.get("response")).get("items"))
    findings = []
    for row in map(as_dict, rows[: data.limit]):
        link = row.get("link")
        if not isinstance(link, str):
            continue
        if link.startswith("t.me/"):
            link = f"https://{link}"
        parts = urlsplit(link)
        if (
            row.get("is_deleted")
            or parts.scheme != "https"
            or parts.netloc != "t.me"
            or not re.fullmatch(r"/[A-Za-z][A-Za-z0-9_]{3,31}/[0-9]+", parts.path)
        ):
            continue
        url = f"https://t.me{parts.path}"
        excerpt = text_excerpt(row.get("text"))
        findings.append(
            context.observation(
                url,
                "TGStat indexed a public Telegram post for the query",
                key=excerpt,
                excerpt=excerpt,
                indexed=True,
                published_at=timestamp(row.get("date")),
                metadata={"channel_id": row.get("channel_id"), "post_id": row.get("id")},
                limitations=[
                    "Check the public post for the context and whether it is still available."
                ],
            )
        )
    return Collection(findings)
