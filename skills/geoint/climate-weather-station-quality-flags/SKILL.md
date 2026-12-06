---
name: climate-weather-station-quality-flags
description: Check why a single meteorological observation is flagged.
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

Check why a single meteorological observation is flagged.

## Когда запускать

Scope the request to this question about a public subject. Check why a single meteorological observation is flagged.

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

1. Read source-specific quality marker and raw observation with timestamp.
2. Apply this acceptance test. Record whether flag denotes estimated, suspect, corrected or missing value.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record whether flag denotes estimated, suspect, corrected or missing value. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare an independent official source over same interval.

## Проверка совпадений

Record whether flag denotes estimated, suspect, corrected or missing value.

## Ошибки и ограничения

A clean-looking numeric value can still carry a quality warning.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public meteorological station ID and UTC date range"}
```

```json
{"evidence": [], "limitations": ["A clean-looking numeric value can still carry a quality warning."]}
```
