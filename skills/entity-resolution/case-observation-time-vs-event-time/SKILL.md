---
name: case-observation-time-vs-event-time
description: Correct temporal ordering in a report where collection timestamps replace
  event dates.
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

Correct temporal ordering in a report where collection timestamps replace event dates.

## Когда запускать

Scope the request to this question about a public subject. Correct temporal ordering in a report where collection timestamps replace event dates.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Inspect record metadata and categorize date roles before building a timeline.
2. Apply this acceptance test. Place event date only when documented; label observation date explicitly for undated evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Place event date only when documented; label observation date explicitly for undated evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check original publication or timestamped official event record.

## Проверка совпадений

Place event date only when documented; label observation date explicitly for undated evidence.

## Ошибки и ограничения

Sorting by collected time can invert actual event chronology.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["Sorting by collected time can invert actual event chronology."]}
```
