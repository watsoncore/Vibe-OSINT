---
name: case-hypothesis-to-source-verification
description: Validate a model-proposed follow-up using exact historical evidence.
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

Validate a model-proposed follow-up using exact historical evidence.

## Когда запускать

Scope the request to this question about a public subject. Validate a model-proposed follow-up using exact historical evidence.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Extract candidate identifier and requested action from the model output; run a permitted relevant source query.
2. Apply this acceptance test. Bind the result to the original evidence ID and separate confirmation from interpretation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Bind the result to the original evidence ID and separate confirmation from interpretation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Record rejected pivots with the failed exact check.

## Проверка совпадений

Bind the result to the original evidence ID and separate confirmation from interpretation.

## Ошибки и ограничения

A model text suggestion is not evidence itself.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A model text suggestion is not evidence itself."]}
```
