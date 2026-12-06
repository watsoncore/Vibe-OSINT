---
name: climate-sea-ice-extent-vs-area
description: Check whether a quoted sea-ice statistic uses extent or actual area.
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

Check whether a quoted sea-ice statistic uses extent or actual area.

## Когда запускать

Scope the request to this question about a public subject. Check whether a quoted sea-ice statistic uses extent or actual area.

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

1. Read official product legend and concentration threshold before comparing values.
2. Apply this acceptance test. Record area aggregation and unit. Keep extent and area as separate statistics.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record area aggregation and unit. Keep extent and area as separate statistics. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare date-specific concentration maps for regional context.

## Проверка совпадений

Record area aggregation and unit. Keep extent and area as separate statistics.

## Ошибки и ограничения

Thresholds and resolution limit exact boundary interpretation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NSIDC Sea Ice Index monthly data for September 2024, Arctic region"}
```

```json
{"evidence": [], "limitations": ["Thresholds and resolution limit exact boundary interpretation."]}
```
