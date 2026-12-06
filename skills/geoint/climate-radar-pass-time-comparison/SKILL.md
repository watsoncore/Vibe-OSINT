---
name: climate-radar-pass-time-comparison
description: Compare two public SAR acquisitions before interpreting change.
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

Compare two public SAR acquisitions before interpreting change.

## Когда запускать

Scope the request to this question about a public subject. Compare two public SAR acquisitions before interpreting change.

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

1. Open Copernicus product records and record direction, polarization and acquisition time.
2. Apply this acceptance test. Require comparable geometry before evaluating backscatter change.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require comparable geometry before evaluating backscatter change. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check optical or official incident data for separate corroboration.

## Проверка совпадений

Require comparable geometry before evaluating backscatter change.

## Ошибки и ограничения

Different orbit directions can change layover and shadow.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NASA Worldview public imagery layer and UTC observation date for a documented regional event"}
```

```json
{"evidence": [], "limitations": ["Different orbit directions can change layover and shadow."]}
```
