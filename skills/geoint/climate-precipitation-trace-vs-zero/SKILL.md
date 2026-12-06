---
name: climate-precipitation-trace-vs-zero
description: Interpret a trace precipitation flag in official records.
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

Interpret a trace precipitation flag in official records.

## Когда запускать

Scope the request to this question about a public subject. Interpret a trace precipitation flag in official records.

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

1. Read observation flag and measurement unit from the dataset codebook.
2. Apply this acceptance test. Represent trace, measured zero and missing separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Represent trace, measured zero and missing separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find nearby documented stations for context while retaining station scope.

## Проверка совпадений

Represent trace, measured zero and missing separately.

## Ошибки и ограничения

Thresholds and instrument sensitivity vary.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NOAA GHCN-Daily station USW00094728 and a daily precipitation row with measurement flags"}
```

```json
{"evidence": [], "limitations": ["Thresholds and instrument sensitivity vary."]}
```
