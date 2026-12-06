---
name: case-graph-duplicate-edge-control
description: Avoid counting repeated observations as additional economic or social
  events.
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

Avoid counting repeated observations as additional economic or social events.

## Когда запускать

Scope the request to this question about a public subject. Avoid counting repeated observations as additional economic or social events.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Compare event ID and network or platform, then group repeated reports that reference the same event.
2. Apply this acceptance test. Preserve independent evidence observations on a single event edge when exact identity matches.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Preserve independent evidence observations on a single event edge when exact identity matches. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check later corrections and time-sensitive state changes separately.

## Проверка совпадений

Preserve independent evidence observations on a single event edge when exact identity matches.

## Ошибки и ограничения

A duplicate URL does not always mean duplicate event coverage.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A duplicate URL does not always mean duplicate event coverage."]}
```
