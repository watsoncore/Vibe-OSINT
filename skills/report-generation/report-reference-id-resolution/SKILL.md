---
name: report-reference-id-resolution
description: Verify that every finding in an exported graph resolves back to evidence.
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

Verify that every finding in an exported graph resolves back to evidence.

## Когда запускать

Scope the request to this question about a public subject. Verify that every finding in an exported graph resolves back to evidence.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Join edge evidence IDs against the exact case ledger and inspect references with missing values.
2. Apply this acceptance test. Confirm node identity and edge provenance from cited rows.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Confirm node identity and edge provenance from cited rows. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Export a corrected subset or reconnect links explicitly rather than guessing.

## Проверка совпадений

Confirm node identity and edge provenance from cited rows.

## Ошибки и ограничения

Typed graph formats can truncate or stringify identifiers.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Typed graph formats can truncate or stringify identifiers."]}
```
