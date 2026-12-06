---
name: report-missing-artifact-notice
description: Mark a missing source attachment without silently swapping in another
  file.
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

Mark a missing source attachment without silently swapping in another file.

## Когда запускать

Scope the request to this question about a public subject. Mark a missing source attachment without silently swapping in another file.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Record exact expected artifact, API response or UI visibility and capture time.
2. Apply this acceptance test. Preserve link and authoritative listing as limited evidence, rather than a file-content claim.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Preserve link and authoritative listing as limited evidence, rather than a file-content claim. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find a licensed primary copy or documented successor artifact.

## Проверка совпадений

Preserve link and authoritative listing as limited evidence, rather than a file-content claim.

## Ошибки и ограничения

Attachments can be temporarily unavailable.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Attachments can be temporarily unavailable."]}
```
