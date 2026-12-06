---
name: world-bank-page-total-verification
description: Verify that a public data extraction covers all planned pages.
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

Verify that a public data extraction covers all planned pages.

## Когда запускать

Scope the request to this question about a public subject. Verify that a public data extraction covers all planned pages.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read the API envelope pages, per_page and total fields before collecting records.
2. Apply this acceptance test. Compare unique economy/indicator/period keys to documented total.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare unique economy/indicator/period keys to documented total. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Narrow date and indicator sets if volume is excessive.

## Проверка совпадений

Compare unique economy/indicator/period keys to documented total.

## Ошибки и ограничения

Aggregates enter the total whenever filters include them.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "WLD GDP (current US$)"}
```

```json
{"evidence": [], "limitations": ["Aggregates enter the total whenever filters include them."]}
```
