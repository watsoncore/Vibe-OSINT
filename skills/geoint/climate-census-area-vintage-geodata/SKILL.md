---
name: climate-census-area-vintage-geodata
description: Check that a public statistic is mapped to the right area boundary vintage.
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

Check that a public statistic is mapped to the right area boundary vintage.

## Когда запускать

Scope the request to this question about a public subject. Check that a public statistic is mapped to the right area boundary vintage.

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

1. Read data year and geographic identifier, then match the original boundary release.
2. Apply this acceptance test. Use consistent identifier and vintage before spatial joins.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use consistent identifier and vintage before spatial joins. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check published relationship files for changed boundaries.

## Проверка совпадений

Use consistent identifier and vintage before spatial joins.

## Ошибки и ограничения

A city name can span several datasets and periods.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "US Census tract boundary vintages 2010 and 2020 with a GEOID crosswalk"}
```

```json
{"evidence": [], "limitations": ["A city name can span several datasets and periods."]}
```
