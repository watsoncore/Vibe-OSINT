---
name: report-resolution-outcome-tables
description: Build an evidence table showing how candidate matches were accepted or
  rejected.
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

Build an evidence table showing how candidate matches were accepted or rejected.

## Когда запускать

Scope the request to this question about a public subject. Build an evidence table showing how candidate matches were accepted or rejected.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. List candidate identifier, tested criteria, matching evidence IDs and outcome.
2. Apply this acceptance test. Keep rejection reason and unresolved state reproducible.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep rejection reason and unresolved state reproducible. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Add next primary lookup only for meaningful unresolved candidates.

## Проверка совпадений

Keep rejection reason and unresolved state reproducible.

## Ошибки и ограничения

One missing field does not prove a candidate false.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["One missing field does not prove a candidate false."]}
```
