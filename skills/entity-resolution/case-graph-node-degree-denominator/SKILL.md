---
name: case-graph-node-degree-denominator
description: Interpret a graph node's degree without overclaiming importance.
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

Interpret a graph node's degree without overclaiming importance.

## Когда запускать

Scope the request to this question about a public subject. Interpret a graph node's degree without overclaiming importance.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Check graph filters, observation window and whether counted edges represent events or aggregate links.
2. Apply this acceptance test. Report node and edge scope and distinguish direction where relevant.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Report node and edge scope and distinguish direction where relevant. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare another window and alternative edge aggregation.

## Проверка совпадений

Report node and edge scope and distinguish direction where relevant.

## Ошибки и ограничения

Coverage can drive degree independently of relevance.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["Coverage can drive degree independently of relevance."]}
```
