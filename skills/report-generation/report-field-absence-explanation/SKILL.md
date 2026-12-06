---
name: report-field-absence-explanation
description: Explain why a requested field is absent from evidence output.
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

Explain why a requested field is absent from evidence output.

## Когда запускать

Scope the request to this question about a public subject. Explain why a requested field is absent from evidence output.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Read provider outcome, schema and entitlement or coverage status for the exact request.
2. Apply this acceptance test. Distinguish unsupported, missing permissions, empty result and transient failure.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish unsupported, missing permissions, empty result and transient failure. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Try a specifically capable public source when allowed.

## Проверка совпадений

Distinguish unsupported, missing permissions, empty result and transient failure.

## Ошибки и ограничения

An empty field cannot support a numeric zero without a defined contract.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["An empty field cannot support a numeric zero without a defined contract."]}
```
