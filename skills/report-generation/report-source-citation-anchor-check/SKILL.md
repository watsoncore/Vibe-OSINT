---
name: report-source-citation-anchor-check
description: Verify all anchor links land on the claim they supposedly establish.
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

Verify all anchor links land on the claim they supposedly establish.

## Когда запускать

Scope the request to this question about a public subject. Verify all anchor links land on the claim they supposedly establish.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Open each source link in a bounded report section and check exact page, timecode or section anchor.
2. Apply this acceptance test. Mark links that redirect to a general page and retain precise passage label.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Mark links that redirect to a general page and retain precise passage label. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find stable paths for references to deeply nested material.

## Проверка совпадений

Mark links that redirect to a general page and retain precise passage label.

## Ошибки и ограничения

Some anchors are generated or mutable.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Some anchors are generated or mutable."]}
```
