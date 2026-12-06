---
name: case-public-evidence-minimization
description: Minimize unnecessary service data in a public-source evidence bundle.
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

Minimize unnecessary service data in a public-source evidence bundle.

## Когда запускать

Scope the request to this question about a public subject. Minimize unnecessary service data in a public-source evidence bundle.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Retain source identifiers, dates and short relevant excerpts; check fields before exporting.
2. Apply this acceptance test. Omit unrelated credentials, personal contact data and raw records unrelated to the case.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Omit unrelated credentials, personal contact data and raw records unrelated to the case. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Keep protected full material only if the operator is authorized and it is necessary.

## Проверка совпадений

Omit unrelated credentials, personal contact data and raw records unrelated to the case.

## Ошибки и ограничения

Bulk export can contain unexpected sensitive fields.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["Bulk export can contain unexpected sensitive fields."]}
```
