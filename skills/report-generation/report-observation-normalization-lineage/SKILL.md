---
name: report-observation-normalization-lineage
description: Make a report reproduce a transformation from raw record to normalized
  claim.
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

Make a report reproduce a transformation from raw record to normalized claim.

## Когда запускать

Scope the request to this question about a public subject. Make a report reproduce a transformation from raw record to normalized claim.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Keep original field name/value and documented conversion formula or normalization rule.
2. Apply this acceptance test. Verify the original source still returns the exact referenced value when possible.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify the original source still returns the exact referenced value when possible. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Provide a brief second recomputation for key figures.

## Проверка совпадений

Verify the original source still returns the exact referenced value when possible.

## Ошибки и ограничения

Schema revisions can change field semantics.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Schema revisions can change field semantics."]}
```
