---
name: case-findings-vs-unknown-summary
description: Prepare a concise report that expresses verified facts and unresolved
  questions accurately.
version: 1.0.0
category: entity-resolution
implementation: methodological
requires:
  providers: []
  tools:
  - llm
  - browser
  - sqlite
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Prepare a concise report that expresses verified facts and unresolved questions accurately.

## Когда запускать

Scope the request to this question about a public subject. Prepare a concise report that expresses verified facts and unresolved questions accurately.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Group final assertions by specific evidence IDs and place contradictory or missing observations alongside those claims.
2. Apply this acceptance test. Use source URLs and quote precise claim text; never promote an unresolved candidate to a fact.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use source URLs and quote precise claim text; never promote an unresolved candidate to a fact. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Create a short list of prioritized verification questions from gaps.

## Проверка совпадений

Use source URLs and quote precise claim text; never promote an unresolved candidate to a fact.

## Ошибки и ограничения

A polished narrative can hide missing evidence.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A polished narrative can hide missing evidence."]}
```
