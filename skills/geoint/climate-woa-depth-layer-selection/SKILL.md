---
name: climate-woa-depth-layer-selection
description: Verify which depth layer a cited public ocean atlas plot represents.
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

Verify which depth layer a cited public ocean atlas plot represents.

## Когда запускать

Scope the request to this question about a public subject. Verify which depth layer a cited public ocean atlas plot represents.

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

1. Check product metadata for standard level, season, grid and variable, then compare legends.
2. Apply this acceptance test. Bind exact depth units and seasonal period before citing the value.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Bind exact depth units and seasonal period before citing the value. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare additional depth levels for gradient context.

## Проверка совпадений

Bind exact depth units and seasonal period before citing the value.

## Ошибки и ограничения

An interpolated atlas value may differ from an in-situ measurement.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NOAA World Ocean Atlas 2023 temperature field, depth 100 m and its grid reference"}
```

```json
{"evidence": [], "limitations": ["An interpolated atlas value may differ from an in-situ measurement."]}
```
