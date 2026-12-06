from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import UTC, datetime
from html.parser import HTMLParser
from typing import Any, Protocol
from uuid import uuid4

import httpx

from ..evidence import Entity, Evidence, Relationship, evidence_id
from ..http import ProviderError


@dataclass
class Collection:
    findings: list[Evidence] = field(default_factory=list)
    relationships: list[Relationship] = field(default_factory=list)
    partial: bool = False
    next_offset: int | None = None
    reference: str | None = None


@dataclass(frozen=True)
class Context:
    client: httpx.AsyncClient
    provider: str
    subject: Entity
    query_id: str = field(default_factory=lambda: uuid4().hex)
    parent_evidence_id: str | None = None

    def observation(
        self,
        url: str,
        claim: str,
        *,
        key: str = "",
        excerpt: str = "",
        published_at: datetime | None = None,
        indexed: bool = False,
        limitations: list[str] | None = None,
        metadata: dict | None = None,
        entity: Entity | None = None,
    ) -> Evidence:
        subject = entity or self.subject
        record = json.dumps(
            [key, excerpt, published_at.isoformat() if published_at else None, metadata],
            sort_keys=True,
        )
        return Evidence(
            id=evidence_id(subject, self.provider, url, record, claim),
            entity=subject,
            source=self.provider,
            source_url=url,
            query_id=self.query_id,
            query=self.subject.value,
            claim=claim,
            excerpt=excerpt,
            published_at=published_at,
            verification_status="indexed_excerpt" if indexed else "source_checked",
            limitations=limitations or [],
            metadata=metadata or {},
            parent_evidence_id=self.parent_evidence_id,
        )


class Adapter(Protocol):
    async def __call__(self, context: Context, data: Any) -> Collection: ...


class _TextParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def text_excerpt(value: object, size: int = 550) -> str:
    if not isinstance(value, str):
        return ""
    parser = _TextParser()
    parser.feed(value[:6000])
    parser.close()
    return " ".join(" ".join(parser.parts).split())[:size]


def timestamp(value: object) -> datetime | None:
    try:
        if isinstance(value, str):
            stamp = datetime.fromisoformat(value)
            return stamp if stamp.tzinfo else stamp.replace(tzinfo=UTC)
        if isinstance(value, int) and not isinstance(value, bool):
            return datetime.fromtimestamp(value, tz=UTC)
    except (ValueError, OverflowError, OSError):
        return None
    return None


def required_text(value: object, max_length: int = 400) -> str:
    if not isinstance(value, str) or not value.strip() or len(value) > max_length:
        raise ProviderError("invalid-response")
    return value
