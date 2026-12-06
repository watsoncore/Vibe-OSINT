---
name: climate-satellite-aerosol-scope
description: Assess what an official aerosol optical depth layer can support.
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

Assess what an official aerosol optical depth layer can support.

## Когда запускать

Scope the request to this question about a public subject. Assess what an official aerosol optical depth layer can support.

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

1. Open NASA Worldview layer details and note sensor date, retrieval quality and cloud masking.
2. Apply this acceptance test. Distinguish column aerosol optical depth from measured ground-level concentration.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish column aerosol optical depth from measured ground-level concentration. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare official air-quality station data for ground claims.

## Проверка совпадений

Distinguish column aerosol optical depth from measured ground-level concentration.

## Ошибки и ограничения

AOD varies with aerosol height and atmospheric conditions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NASA Worldview public imagery layer and UTC observation date for a documented regional event"}
```

```json
{"evidence": [], "limitations": ["AOD varies with aerosol height and atmospheric conditions."]}
```
