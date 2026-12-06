---
name: geo-map-datum-reprojection
description: Reconcile differing coordinates from a published survey map and a modern
  dataset.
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

Reconcile differing coordinates from a published survey map and a modern dataset.

## Когда запускать

Scope the request to this question about a public subject. Reconcile differing coordinates from a published survey map and a modern dataset.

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

1. Identify the original CRS and zone from the map legend then reproject using a documented GIS transformation.
2. Apply this acceptance test. Check transformation units, datum and accuracy with two known control points.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check transformation units, datum and accuracy with two known control points. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare a current national geodetic authority conversion tool.

## Проверка совпадений

Check transformation units, datum and accuracy with two known control points.

## Ошибки и ограничения

A CRS label without transformation details can leave meter-scale ambiguity.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["A CRS label without transformation details can leave meter-scale ambiguity."]}
```
