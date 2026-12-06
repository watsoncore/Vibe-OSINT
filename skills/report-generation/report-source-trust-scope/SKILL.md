---
name: report-source-trust-scope
description: Explain scope of authority in a report that relies on official and public
  sources.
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

Explain scope of authority in a report that relies on official and public sources.

## Когда запускать

Scope the request to this question about a public subject. Explain scope of authority in a report that relies on official and public sources.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. For each consequential claim note whether source is official issuer, witness, derivative or commentary.
2. Apply this acceptance test. Verify that the source has direct authority for that type of claim, regardless of site reputation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify that the source has direct authority for that type of claim, regardless of site reputation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Seek a matching primary statement for any strong claim lacking one.

## Проверка совпадений

Verify that the source has direct authority for that type of claim, regardless of site reputation.

## Ошибки и ограничения

A first-party statement can report only organizational knowledge.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["A first-party statement can report only organizational knowledge."]}
```
