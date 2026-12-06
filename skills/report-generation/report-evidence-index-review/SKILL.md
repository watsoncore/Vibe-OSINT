---
name: report-evidence-index-review
description: Build a compact citation index mapping report assertions to reusable
  sources.
version: 1.0.0
category: report-generation
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - llm
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Build a compact citation index mapping report assertions to reusable sources.

## Когда запускать

Scope the request to this question about a public subject. Build a compact citation index mapping report assertions to reusable sources.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Give each assertion a stable local ID, then record linked evidence IDs and exact page or position.
2. Apply this acceptance test. Verify links and evidence IDs under the same case namespace.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify links and evidence IDs under the same case namespace. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Fold duplicate sources without losing source lineage.

## Проверка совпадений

Verify links and evidence IDs under the same case namespace.

## Ошибки и ограничения

A bibliography alone cannot show which fact uses which source.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["A bibliography alone cannot show which fact uses which source."]}
```
