---
name: climate-fire-sensor-overpass-gap
description: Check whether a fire detection gap corresponds to missing overpass coverage.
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

Check whether a fire detection gap corresponds to missing overpass coverage.

## Когда запускать

Scope the request to this question about a public subject. Check whether a fire detection gap corresponds to missing overpass coverage.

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

1. Compare active-fire layer acquisition times, cloud flags and swath footprint around the area.
2. Apply this acceptance test. Do not equate lack of detection with fire cessation unless visible swath coverage supports it.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Do not equate lack of detection with fire cessation unless visible swath coverage supports it. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check official incident updates and another sensor.

## Проверка совпадений

Do not equate lack of detection with fire cessation unless visible swath coverage supports it.

## Ошибки и ограничения

Overpass scheduling limits temporal coverage.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NASA Worldview public imagery layer and UTC observation date for a documented regional event"}
```

```json
{"evidence": [], "limitations": ["Overpass scheduling limits temporal coverage."]}
```
