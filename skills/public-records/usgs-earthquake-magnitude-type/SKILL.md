---
name: usgs-earthquake-magnitude-type
description: Verify which magnitude scale a cited earthquake source reported.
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

Verify which magnitude scale a cited earthquake source reported.

## Когда запускать

Scope the request to this question about a public subject. Verify which magnitude scale a cited earthquake source reported.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read /fdsnws/event/1/query?format=geojson&eventid={id}; inspect mag and magType.
2. Apply this acceptance test. Keep scale, update time and status separate from rounded media figures.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep scale, update time and status separate from rounded media figures. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare alternate source products and versions.

## Проверка совпадений

Keep scale, update time and status separate from rounded media figures.

## Ошибки и ограничения

Moment and local magnitudes describe different measurements.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "USGS earthquake event us6000jllz"}
```

```json
{"evidence": [], "limitations": ["Moment and local magnitudes describe different measurements."]}
```
