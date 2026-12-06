---
name: public-dataset-seasonal-adjustment
description: Distinguish seasonally adjusted and unadjusted readings of the same official
  metric.
version: 1.0.0
category: public-records
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - browser
  - world-bank-api
  - wikidata
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Distinguish seasonally adjusted and unadjusted readings of the same official metric.

## Когда запускать

Scope the request to this question about a public subject. Distinguish seasonally adjusted and unadjusted readings of the same official metric.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Compare identifiers and adjustment notes from the statistical agency.
2. Apply this acceptance test. Use matching adjustment choices for rate comparisons.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use matching adjustment choices for rate comparisons. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check release table footnotes for methodology changes.

## Проверка совпадений

Use matching adjustment choices for rate comparisons.

## Ошибки и ограничения

Adjusted and raw values can legitimately diverge.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official indicator release with a source table, version, period and published series definition"}
```

```json
{"evidence": [], "limitations": ["Adjusted and raw values can legitimately diverge."]}
```
