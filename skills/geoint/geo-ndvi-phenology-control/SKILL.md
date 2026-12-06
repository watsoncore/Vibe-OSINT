---
name: geo-ndvi-phenology-control
description: Distinguish seasonal vegetation change from a documented land-cover transition.
version: 1.0.0
category: geoint
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - openstreetmap
  - nasa-worldview
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Distinguish seasonal vegetation change from a documented land-cover transition.

## Когда запускать

Scope the request to this question about a public subject. Distinguish seasonal vegetation change from a documented land-cover transition.

## Входные данные

`subject` is a public landmark, public region, or authorized area with dates and source material. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `openstreetmap`, `nasa-worldview`.

- [Primary documentation 1](https://www.openstreetmap.org/help)
- [Primary documentation 2](https://wiki.openstreetmap.org/wiki/Overpass_API)
- [Primary documentation 3](https://worldview.earthdata.nasa.gov/)
- [Primary documentation 4](https://www.usgs.gov/tools/earthexplorer)
- [Primary documentation 5](https://browser.dataspace.copernicus.eu/)

## Порядок исследования

1. Compare NDVI or near-infrared observations from equivalent seasons across years, including cloud and sensor metadata.
2. Apply this acceptance test. Match date range, quality mask and area; rule out obvious season/drought differences via independent evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match date range, quality mask and area; rule out obvious season/drought differences via independent evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare official land-cover or permit records for the same location.

## Проверка совпадений

Match date range, quality mask and area; rule out obvious season/drought differences via independent evidence.

## Ошибки и ограничения

NDVI also responds to weather and sensor or processing differences.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["NDVI also responds to weather and sensor or processing differences."]}
```
