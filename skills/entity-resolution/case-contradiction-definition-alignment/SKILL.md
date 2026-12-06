---
name: case-contradiction-definition-alignment
description: Check whether two public sources define a disputed metric differently.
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

Check whether two public sources define a disputed metric differently.

## Когда запускать

Scope the request to this question about a public subject. Check whether two public sources define a disputed metric differently.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Extract population, unit, threshold and time meanings from each source's methodology.
2. Apply this acceptance test. Compare the same underlying definition before calling results contradictory.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare the same underlying definition before calling results contradictory. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Record both interpretations and seek an exact-concept primary source.

## Проверка совпадений

Compare the same underlying definition before calling results contradictory.

## Ошибки и ограничения

A shared metric label can mask different measurement choices.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A shared metric label can mask different measurement choices."]}
```
