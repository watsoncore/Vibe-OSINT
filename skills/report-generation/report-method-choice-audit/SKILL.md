---
name: report-method-choice-audit
description: Explain why one provider was used for one claim and another for a different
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

Explain why one provider was used for one claim and another for a different claim.

## Когда запускать

Scope the request to this question about a public subject. Explain why one provider was used for one claim and another for a different claim.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Compare documented capability, source coverage and actual outcomes for each phase.
2. Apply this acceptance test. Require method scope to match claim type and cite source limitations.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require method scope to match claim type and cite source limitations. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use a backup only if it can observe the same fact.

## Проверка совпадений

Require method scope to match claim type and cite source limitations.

## Ошибки и ограничения

A provider's broader branding does not imply field-level availability.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["A provider's broader branding does not imply field-level availability."]}
```
