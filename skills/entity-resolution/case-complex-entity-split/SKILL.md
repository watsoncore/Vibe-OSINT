---
name: case-complex-entity-split
description: Split one overloaded node into genuinely distinct public entities.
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

Split one overloaded node into genuinely distinct public entities.

## Когда запускать

Scope the request to this question about a public subject. Split one overloaded node into genuinely distinct public entities.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Review evidence edges for mixed jurisdictions, roles or versioned IDs, then create separate records for conflicting identities.
2. Apply this acceptance test. Reassign edges only when the cited source names the exact entity.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Reassign edges only when the cited source names the exact entity. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Preserve a candidate alias relation where evidence still overlaps.

## Проверка совпадений

Reassign edges only when the cited source names the exact entity.

## Ошибки и ограничения

A correct split can leave some earlier claims unresolved.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["A correct split can leave some earlier claims unresolved."]}
```
