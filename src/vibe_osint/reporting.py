from __future__ import annotations

from collections import Counter
from urllib.parse import urldefrag

from .evidence import Entity, Evidence, RunResult
from .ledger import Ledger


def graph(runs: list[RunResult]) -> dict:
    nodes: dict[str, Entity] = {}
    edges: dict[tuple[str, str, str], set[str]] = {}

    def add(entity: Entity) -> str:
        key = f"{entity.type}:{entity.value}"
        nodes[key] = entity
        return key

    for run in runs:
        add(run.entity)
        for finding in run.findings:
            add(finding.entity)
        for edge in run.relationships:
            key = (add(edge.subject), edge.predicate, add(edge.object))
            edges.setdefault(key, set()).update(edge.evidence_ids)
    return {
        "nodes": [{"id": key, **entity.model_dump()} for key, entity in sorted(nodes.items())],
        "edges": [
            {"subject": left, "predicate": predicate, "object": right, "evidence_ids": sorted(ids)}
            for (left, predicate, right), ids in sorted(edges.items())
        ],
    }


def case_report(ledger: Ledger, case: str, *, public_only: bool = False) -> dict:
    runs = ledger.runs(case)
    if public_only:
        runs = [run for run in runs if run.skill != "leak-exposure-audit"]
    findings: dict[str, Evidence] = {}
    for run in runs:
        for item in run.findings:
            findings.setdefault(item.id, item)
    timeline = sorted(
        findings.values(),
        key=lambda item: (
            item.published_at or item.observed_at,
            item.id,
        ),
    )
    states = Counter(f"{item.provider}:{item.state}" for run in runs for item in run.outcomes)
    by_url: dict[str, list[str]] = {}
    for finding in timeline:
        by_url.setdefault(finding.source_url, []).append(finding.id)
    return {
        "case": case,
        "run_count": len(runs),
        "outcomes": dict(sorted(states.items())),
        "runs": [
            {
                "id": run.run_id,
                "skill": run.skill,
                "observed_at": run.observed_at.isoformat(),
                "parent_evidence_id": run.parent_evidence_id,
                "decision": run.decision,
                "outcomes": [item.model_dump(mode="json") for item in run.outcomes],
            }
            for run in runs
        ],
        "findings": [item.model_dump(mode="json") for item in timeline],
        "graph": graph(runs),
        "shared_sources": {url: ids for url, ids in by_url.items() if len(ids) > 1},
        "contradictions": sorted({item for run in runs for item in run.contradictions}),
        "unverified_hypotheses": sorted(
            {item for run in runs for item in run.unverified_hypotheses}
        ),
    }


def compare_findings(left: Evidence, right: Evidence) -> dict:
    same_source_url = urldefrag(left.source_url).url == urldefrag(right.source_url).url
    same_entity = left.entity == right.entity
    checked = all(item.verification_status == "source_checked" for item in (left, right))
    if same_source_url:
        status = "shared-source"
    elif same_entity and checked:
        status = "matching-identifier"
    elif same_entity:
        status = "candidate-match"
    else:
        status = "different-identifiers"
    return {
        "status": status,
        "evidence_ids": [left.id, right.id],
        "entities": [left.entity.model_dump(), right.entity.model_dump()],
        "same_source_url": same_source_url,
        "same_provider": left.source == right.source,
        "source_urls": [left.source_url, right.source_url],
    }


def _literal(text: str) -> str:
    # Keep upstream prose inert in Markdown, including embedded HTML and links.
    return "".join(
        f"&#{ord(char)};" if char in r"\`*_{}[]<>()#!|&~" else char
        for char in " ".join(text.split())
    )


def markdown(report: dict) -> str:
    lines = [
        f"# Case {report['case']}",
        "",
        f"{report['run_count']} recorded runs.",
        "",
        "## Provider outcomes",
        "",
    ]
    lines.extend(
        f"- {provider} ({state}) × {number}"
        for key, number in report["outcomes"].items()
        for provider, state in [key.split(":", 1)]
    )
    lines += ["", "## Timeline", ""]
    for item in report["findings"]:
        date = item["published_at"] or item["observed_at"]
        when = "published" if item["published_at"] else "observed"
        lines += [
            (
                f"- **{date} ({when})** — {_literal(item['claim'])} "
                f"({item['id']}, {item['verification_status']})"
            ),
        ]
        if item["excerpt"]:
            lines.append(f"  - {_literal(item['excerpt'])}")
        if item["parent_evidence_id"]:
            lines.append(f"  - Follow-up to {item['parent_evidence_id']}")
        lines.extend(f"  - {_literal(value)}" for value in item["limitations"])
        lines.append(f"  - {_literal(item['source_url'])}")
    for title, key in (
        ("Contradictions", "contradictions"),
        ("Hypotheses for review", "unverified_hypotheses"),
    ):
        if report[key]:
            lines += ["", f"## {title}", ""]
            lines.extend(f"- {_literal(item)}" for item in report[key])
    return "\n".join(lines) + "\n"
