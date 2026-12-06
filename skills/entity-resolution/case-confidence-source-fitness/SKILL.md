---
name: case-confidence-source-fitness
description: Assess how suitable a source is for a specific type of claim.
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

Assess how suitable a source is for a specific type of claim.

## Когда запускать

Scope the request to this question about a public subject. Assess how suitable a source is for a specific type of claim.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Compare legal authority, direct observation and relevance at the relevant date, then record confidence rationale.
2. Apply this acceptance test. Prefer source fitness to a global reputation label. Explain uncertainty and scope.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Prefer source fitness to a global reputation label. Explain uncertainty and scope. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find a source with direct responsibility for that field.

## Проверка совпадений

Prefer source fitness to a global reputation label. Explain uncertainty and scope.

## Ошибки и ограничения

An authoritative institution may still aggregate some third-party facts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["An authoritative institution may still aggregate some third-party facts."]}
```
