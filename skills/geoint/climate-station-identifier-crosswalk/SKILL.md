---
name: climate-station-identifier-crosswalk
description: Resolve a public weather station across datasets without joining by name.
version: 1.0.0
category: geoint
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - noaa-data
  - nasa-worldview
  - usgs
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Resolve a public weather station across datasets without joining by name.

## Когда запускать

Scope the request to this question about a public subject. Resolve a public weather station across datasets without joining by name.

## Входные данные

`subject` is a public station, product, geographic area or officially documented event. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `noaa-data`, `nasa-worldview`, `usgs`.

- [Primary documentation 1](https://www.ncei.noaa.gov/access)
- [Primary documentation 2](https://worldview.earthdata.nasa.gov/)
- [Primary documentation 3](https://www.usgs.gov/tools/earthexplorer)
- [Primary documentation 4](https://browser.dataspace.copernicus.eu/)
- [Primary documentation 5](https://www.wmo.int/)

## Порядок исследования

1. Compare official station catalog IDs, coordinates, operator and active intervals.
2. Apply this acceptance test. Require geographic and temporal compatibility before confirming shared station identity.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require geographic and temporal compatibility before confirming shared station identity. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up historical station moves using metadata.

## Проверка совпадений

Require geographic and temporal compatibility before confirming shared station identity.

## Ошибки и ограничения

Names may be used for multiple rural and city stations.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public meteorological station ID and UTC date range"}
```

```json
{"evidence": [], "limitations": ["Names may be used for multiple rural and city stations."]}
```
