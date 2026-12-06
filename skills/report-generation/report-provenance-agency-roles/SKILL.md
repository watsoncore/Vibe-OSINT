---
name: report-provenance-agency-roles
description: Display the different public actors behind a recorded assertion.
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

Display the different public actors behind a recorded assertion.

## Когда запускать

Scope the request to this question about a public subject. Display the different public actors behind a recorded assertion.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Separate the authoring agency, collector, archive and redistributor in provenance metadata.
2. Apply this acceptance test. Only assign originating-author role when it is supported by the source.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Only assign originating-author role when it is supported by the source. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open included copyright or institutional provenance fields.

## Проверка совпадений

Only assign originating-author role when it is supported by the source.

## Ошибки и ограничения

Ownership of a website does not make it the originating author.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Ownership of a website does not make it the originating author."]}
```
