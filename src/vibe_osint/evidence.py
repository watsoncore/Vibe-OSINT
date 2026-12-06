from __future__ import annotations

import json
from datetime import UTC, datetime
from hashlib import sha256
from typing import Annotated, Literal
from urllib.parse import urlsplit

from pydantic import (
    AfterValidator,
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    StringConstraints,
    model_validator,
)

Identifier = Annotated[str, StringConstraints(pattern=r"^[a-z][a-z0-9-]{0,62}$")]
CaseName = Annotated[str, StringConstraints(pattern=r"^[a-zA-Z0-9][a-zA-Z0-9_-]{0,63}$")]
ShortText = Annotated[str, StringConstraints(min_length=1, max_length=400)]
Excerpt = Annotated[str, StringConstraints(max_length=800)]
EvidenceId = Annotated[str, StringConstraints(pattern=r"^ev-[0-9a-f]{24}$")]


def public_url(value: str) -> str:
    parts = urlsplit(value)
    if parts.scheme not in {"https", "http"} or not parts.hostname or parts.username is not None:
        raise ValueError("expected an HTTP(S) source URL without user info")
    if any(char.isspace() or ord(char) < 32 for char in value) or "\\" in value:
        raise ValueError("invalid source URL")
    return value


SourceURL = Annotated[str, StringConstraints(max_length=2048), AfterValidator(public_url)]


def now() -> datetime:
    return datetime.now(UTC)


class Model(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class Entity(Model):
    type: Identifier
    value: ShortText


class Evidence(Model):
    id: EvidenceId
    entity: Entity
    source: Identifier
    source_url: SourceURL
    observed_at: AwareDatetime = Field(default_factory=now)
    published_at: AwareDatetime | None = None
    query_id: ShortText
    query: ShortText
    claim: ShortText
    excerpt: Excerpt = ""
    confidence: Literal["high", "medium", "low"] = "medium"
    verification_status: Literal["source_checked", "indexed_excerpt"] = "source_checked"
    limitations: list[ShortText] = Field(default_factory=list, max_length=10)
    metadata: dict[str, JsonValue] = Field(default_factory=dict)
    parent_evidence_id: EvidenceId | None = None


class Relationship(Model):
    subject: Entity
    predicate: Identifier
    object: Entity
    evidence_ids: list[EvidenceId] = Field(min_length=1, max_length=50)


class ProviderOutcome(Model):
    provider: Identifier
    state: Literal["ok", "empty", "partial", "skipped", "error"]
    code: Identifier | None = None
    http_status: int | None = Field(default=None, ge=100, le=599)
    retry_after: int | None = Field(default=None, ge=0)
    next_offset: int | None = Field(default=None, ge=1)
    reference: ShortText | None = None


class GraphEdge(Model):
    subject: Annotated[str, StringConstraints(max_length=470)]
    predicate: Identifier
    object: Annotated[str, StringConstraints(max_length=470)]
    evidence_ids: list[EvidenceId]


class CaseReportPage(Model):
    case: CaseName
    run_count: int
    outcomes: dict[str, int]
    findings: list[Evidence]
    edges: list[GraphEdge]
    next_offset: int | None


class RunResult(Model):
    run_id: ShortText
    case: CaseName
    skill: Identifier
    entity: Entity
    observed_at: AwareDatetime = Field(default_factory=now)
    findings: list[Evidence] = Field(default_factory=list, max_length=250)
    relationships: list[Relationship] = Field(default_factory=list, max_length=250)
    outcomes: list[ProviderOutcome] = Field(min_length=1, max_length=15)
    parent_evidence_id: EvidenceId | None = None
    pivots: list[ShortText] = Field(default_factory=list, max_length=20)
    decision: dict[str, ShortText] | None = None
    contradictions: list[ShortText] = Field(default_factory=list, max_length=20)
    unverified_hypotheses: list[ShortText] = Field(default_factory=list, max_length=20)

    @model_validator(mode="after")
    def local_relationship_evidence(self) -> RunResult:
        ids = {finding.id for finding in self.findings}
        if any(set(edge.evidence_ids) - ids for edge in self.relationships):
            raise ValueError("relationship refers to evidence outside this run")
        return self


def evidence_id(entity: Entity, source: str, url: str, record_key: str, claim: str) -> str:
    key = json.dumps([entity.type, entity.value, source, url, record_key, claim])
    return f"ev-{sha256(key.encode()).hexdigest()[:24]}"
