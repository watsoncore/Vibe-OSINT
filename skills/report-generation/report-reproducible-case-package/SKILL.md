---
name: report-reproducible-case-package
description: Prepare a case export that another operator can reproduce on public inputs.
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

Prepare a case export that another operator can reproduce on public inputs.

## Когда запускать

Scope the request to this question about a public subject. Prepare a case export that another operator can reproduce on public inputs.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Export scoped input metadata, tool versions, source URLs, dates, result JSON and graph links.
2. Apply this acceptance test. Verify every artifact opens and document conditions that alter a repeat result.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify every artifact opens and document conditions that alter a repeat result. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Run one representative public query against its exact recorded route.

## Проверка совпадений

Verify every artifact opens and document conditions that alter a repeat result.

## Ошибки и ограничения

Live sources and licensed provider access may differ between operators.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Live sources and licensed provider access may differ between operators."]}
```
