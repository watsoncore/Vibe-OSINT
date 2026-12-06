---
name: report-audience-safe-fields
description: Prepare public-facing fields for a report without unnecessary sensitive
  material.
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

Prepare public-facing fields for a report without unnecessary sensitive material.

## Когда запускать

Scope the request to this question about a public subject. Prepare public-facing fields for a report without unnecessary sensitive material.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Review the report against authorization and public-source scope; remove unrelated identifiers and credentials.
2. Apply this acceptance test. Keep evidence sufficient for validation through public source URL and extract.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep evidence sufficient for validation through public source URL and extract. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check screenshots and embedded metadata for unintended visible fields.

## Проверка совпадений

Keep evidence sufficient for validation through public source URL and extract.

## Ошибки и ограничения

Attachments can contain more data than main prose.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Attachments can contain more data than main prose."]}
```
