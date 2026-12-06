---
name: climate-coastal-dem-datum
description: Reconcile elevations from a coastal public dataset and a topographic
  map.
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

Reconcile elevations from a coastal public dataset and a topographic map.

## Когда запускать

Scope the request to this question about a public subject. Reconcile elevations from a coastal public dataset and a topographic map.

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

1. Read vertical datum and units, including geoid vs ellipsoid, and compare geodetic transformation information.
2. Apply this acceptance test. Keep original measurements and quantify uncertainty after conversion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep original measurements and quantify uncertainty after conversion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check local gauge or geodetic control information.

## Проверка совпадений

Keep original measurements and quantify uncertainty after conversion.

## Ошибки и ограничения

Vertical datum differences can be larger than claimed elevation precision.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Coastal digital elevation dataset tile with vertical datum and tide station metadata"}
```

```json
{"evidence": [], "limitations": ["Vertical datum differences can be larger than claimed elevation precision."]}
```
