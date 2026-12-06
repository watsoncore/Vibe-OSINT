---
name: report-lineage-timezone-exhibit
description: Export a timeline with dates anchored to their timezone provenance.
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

Export a timeline with dates anchored to their timezone provenance.

## Когда запускать

Scope the request to this question about a public subject. Export a timeline with dates anchored to their timezone provenance.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Identify which entries have offsets, source local dates or UTC timestamps and format each consistently.
2. Apply this acceptance test. Mark offset assumptions and preserve original source date text.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Mark offset assumptions and preserve original source date text. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check a primary date in an official place/time registry if needed.

## Проверка совпадений

Mark offset assumptions and preserve original source date text.

## Ошибки и ограничения

DST boundaries can change local day interpretation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["DST boundaries can change local day interpretation."]}
```
