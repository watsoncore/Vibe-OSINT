---
name: report-correction-addendum-trace
description: Publish a local draft correction with durable reference to original report
  observation.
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

Publish a local draft correction with durable reference to original report observation.

## Когда запускать

Scope the request to this question about a public subject. Publish a local draft correction with durable reference to original report observation.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Link the old observation, dated replacement source and precise changed fields.
2. Apply this acceptance test. Record corrected and unresolved parts separately and preserve earlier provenance.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record corrected and unresolved parts separately and preserve earlier provenance. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Update impacted summary and graph views consistently.

## Проверка совпадений

Record corrected and unresolved parts separately and preserve earlier provenance.

## Ошибки и ограничения

A source revision can narrow rather than contradict a claim.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["A source revision can narrow rather than contradict a claim."]}
```
