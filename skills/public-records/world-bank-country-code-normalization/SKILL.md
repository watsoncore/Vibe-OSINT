---
name: world-bank-country-code-normalization
description: Crosswalk an economy's code across an official registry and World Bank.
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

Crosswalk an economy's code across an official registry and World Bank.

## Когда запускать

Scope the request to this question about a public subject. Crosswalk an economy's code across an official registry and World Bank.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read iso2Code and ID from country endpoint along with official name.
2. Apply this acceptance test. Match code namespace rather than digits or letters alone.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match code namespace rather than digits or letters alone. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check UN M49 data if the dataset uses numeric codes.

## Проверка совпадений

Match code namespace rather than digits or letters alone.

## Ошибки и ограничения

Statistical economies can use non-ISO codes.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "WLD GDP (current US$)"}
```

```json
{"evidence": [], "limitations": ["Statistical economies can use non-ISO codes."]}
```
