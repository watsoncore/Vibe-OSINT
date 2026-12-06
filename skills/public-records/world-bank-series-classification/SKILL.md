---
name: world-bank-series-classification
description: Verify the precise definition of a World Bank indicator.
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

Verify the precise definition of a World Bank indicator.

## Когда запускать

Scope the request to this question about a public subject. Verify the precise definition of a World Bank indicator.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Call api.worldbank.org/v2/indicator/NY.GDP.MKTP.CD?format=json and read definition, sources and organization.
2. Apply this acceptance test. Compare identifier, units and scale with the alleged series.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare identifier, units and scale with the alleged series. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the source note for methodology changes.

## Проверка совпадений

Compare identifier, units and scale with the alleged series.

## Ошибки и ограничения

Similar indicator names can have different price bases.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "WLD GDP (current US$)"}
```

```json
{"evidence": [], "limitations": ["Similar indicator names can have different price bases."]}
```
