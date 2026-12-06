---
name: usgs-earthquake-felt-vs-modeled-intensity
description: Compare public felt-report observations with modeled shaking estimates.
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

Compare public felt-report observations with modeled shaking estimates.

## Когда запускать

Scope the request to this question about a public subject. Compare public felt-report observations with modeled shaking estimates.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read Did You Feel It and ShakeMap products for the same event, location and intensity definition.
2. Apply this acceptance test. Separate self-reporting from modeled or station data.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate self-reporting from modeled or station data. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check a public regional seismic report.

## Проверка совпадений

Separate self-reporting from modeled or station data.

## Ошибки и ограничения

Public reports exhibit population and response bias.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "USGS earthquake event us6000jllz"}
```

```json
{"evidence": [], "limitations": ["Public reports exhibit population and response bias."]}
```
