---
name: usgs-earthquake-depth-coordinate-order
description: Validate depth and geographic coordinate order for an earthquake.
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

Validate depth and geographic coordinate order for an earthquake.

## Когда запускать

Scope the request to this question about a public subject. Validate depth and geographic coordinate order for an earthquake.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read event geometry and record longitude, latitude and depth in documented order and units.
2. Apply this acceptance test. Compare official map location and depth metadata before conversion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare official map location and depth metadata before conversion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check updated origin products if epicentre was revised.

## Проверка совпадений

Compare official map location and depth metadata before conversion.

## Ошибки и ограничения

Initial depth can be fixed or constrained.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "USGS earthquake event us6000jllz"}
```

```json
{"evidence": [], "limitations": ["Initial depth can be fixed or constrained."]}
```
