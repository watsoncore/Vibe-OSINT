---
name: climate-observed-vs-normal-value
description: Check whether a reported weather figure is an observation or climate
  normal.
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

Check whether a reported weather figure is an observation or climate normal.

## Когда запускать

Scope the request to this question about a public subject. Check whether a reported weather figure is an observation or climate normal.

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

1. Read dataset product label, date and NOAA or official climatological period.
2. Apply this acceptance test. Keep the baseline interval explicitly separate from daily observation interval.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep the baseline interval explicitly separate from daily observation interval. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check source calculation window and spatial resolution.

## Проверка совпадений

Keep the baseline interval explicitly separate from daily observation interval.

## Ошибки и ограничения

Weather and normal values can use different station networks.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public meteorological station ID and UTC date range"}
```

```json
{"evidence": [], "limitations": ["Weather and normal values can use different station networks."]}
```
