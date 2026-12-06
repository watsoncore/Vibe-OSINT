---
name: case-claim-granularity-split
description: Split a compound claim so each part has its own evidence basis.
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

Split a compound claim so each part has its own evidence basis.

## Когда запускать

Scope the request to this question about a public subject. Split a compound claim so each part has its own evidence basis.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Find conjunctions involving different facts, actors, dates or causal assertions and rewrite one testable claim per record.
2. Apply this acceptance test. Map an individual source excerpt to each exact assertion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Map an individual source excerpt to each exact assertion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Mark constituent propositions that still lack evidence.

## Проверка совпадений

Map an individual source excerpt to each exact assertion.

## Ошибки и ограничения

A source may support one clause while failing to establish another.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A source may support one clause while failing to establish another."]}
```
