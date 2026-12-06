---
name: climate-earth-observation-license
description: Verify reuse and attribution terms attached to a satellite product rather
  than its viewer.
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

Verify reuse and attribution terms attached to a satellite product rather than its viewer.

## Когда запускать

Scope the request to this question about a public subject. Verify reuse and attribution terms attached to a satellite product rather than its viewer.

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

1. Open acquisition metadata, product license and data-provider terms for the actual download.
2. Apply this acceptance test. Cite data and processing source independently from viewer provider.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Cite data and processing source independently from viewer provider. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check whether a downstream derivative imposes additional terms.

## Проверка совпадений

Cite data and processing source independently from viewer provider.

## Ошибки и ограничения

A public map screenshot may include third-party layers.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NASA Worldview public imagery layer and UTC observation date for a documented regional event"}
```

```json
{"evidence": [], "limitations": ["A public map screenshot may include third-party layers."]}
```
