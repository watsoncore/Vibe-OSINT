---
name: climate-heat-index-vs-observed-temperature
description: Verify whether a public weather headline describes temperature or apparent
  heat.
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

Verify whether a public weather headline describes temperature or apparent heat.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a public weather headline describes temperature or apparent heat.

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

1. Read original meteorological report and compare observed dry-bulb, humidity and derived heat index labels.
2. Apply this acceptance test. Identify derivation inputs and reporting interval.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Identify derivation inputs and reporting interval. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare official forecast text with observations at the relevant station.

## Проверка совпадений

Identify derivation inputs and reporting interval.

## Ошибки и ограничения

Apparent heat indices are model-derived and can use different formulas.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public meteorological station ID and UTC date range"}
```

```json
{"evidence": [], "limitations": ["Apparent heat indices are model-derived and can use different formulas."]}
```
