---
name: case-graph-isolated-node-explanation
description: Explain an isolated graph record in relation to missing evidence.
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

Explain an isolated graph record in relation to missing evidence.

## Когда запускать

Scope the request to this question about a public subject. Explain an isolated graph record in relation to missing evidence.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Review input evidence uploads, filtering reasons and source coverage before interpreting isolation.
2. Apply this acceptance test. Distinguish no qualifying edges from absence of external connections.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish no qualifying edges from absence of external connections. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Test one plausible relation from a documented source if supported.

## Проверка совпадений

Distinguish no qualifying edges from absence of external connections.

## Ошибки и ограничения

An isolated graph node may reflect unavailable data.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["An isolated graph node may reflect unavailable data."]}
```
