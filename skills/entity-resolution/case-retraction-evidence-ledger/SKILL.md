---
name: case-retraction-evidence-ledger
description: Preserve source correction history when a claim is withdrawn.
version: 1.0.0
category: entity-resolution
implementation: methodological
requires:
  providers: []
  tools:
  - llm
  - browser
  - sqlite
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Preserve source correction history when a claim is withdrawn.

## Когда запускать

Scope the request to this question about a public subject. Preserve source correction history when a claim is withdrawn.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Record original and corrected sources separately, then add a dated retraction or supersession relation.
2. Apply this acceptance test. Identify exact changed or withdrawn claim and citation date.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Identify exact changed or withdrawn claim and citation date. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Update any downstream finding referencing original evidence.

## Проверка совпадений

Identify exact changed or withdrawn claim and citation date.

## Ошибки и ограничения

A correction can address only one part of a larger item.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A correction can address only one part of a larger item."]}
```
