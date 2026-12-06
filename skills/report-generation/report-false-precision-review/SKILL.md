---
name: report-false-precision-review
description: Identify decimals or timestamps that overstate source precision.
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

Identify decimals or timestamps that overstate source precision.

## Когда запускать

Scope the request to this question about a public subject. Identify decimals or timestamps that overstate source precision.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Compare displayed figures against authoritative source rounding and time units.
2. Apply this acceptance test. Rescale or round summary to defensible precision and retain raw fields in evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Rescale or round summary to defensible precision and retain raw fields in evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check whether uncertainty interval should replace a point estimate.

## Проверка совпадений

Rescale or round summary to defensible precision and retain raw fields in evidence.

## Ошибки и ограничения

Number of visible decimals is not necessarily accuracy.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Number of visible decimals is not necessarily accuracy."]}
```
