---
name: climate-air-quality-api-station-context
description: Read an official air-quality observation with unit and averaging period.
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

Read an official air-quality observation with unit and averaging period.

## Когда запускать

Scope the request to this question about a public subject. Read an official air-quality observation with unit and averaging period.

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

1. Check station metadata and pollutant parameter method, then verify measurement time and validated status.
2. Apply this acceptance test. Keep daily average separate from instantaneous or hourly reading.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep daily average separate from instantaneous or hourly reading. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare official quality assurance flags and source agency thresholds.

## Проверка совпадений

Keep daily average separate from instantaneous or hourly reading.

## Ошибки и ограничения

Instrument method and meteorology can affect comparability.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public meteorological station ID and UTC date range"}
```

```json
{"evidence": [], "limitations": ["Instrument method and meteorology can affect comparability."]}
```
