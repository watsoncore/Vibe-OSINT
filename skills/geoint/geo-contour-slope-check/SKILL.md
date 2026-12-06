---
name: geo-contour-slope-check
description: Compare terrain slope in a public image with an official elevation source.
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

Compare terrain slope in a public image with an official elevation source.

## Когда запускать

Scope the request to this question about a public subject. Compare terrain slope in a public image with an official elevation source.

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

1. Read a public DEM or topographic contour dataset for the specified landmark; compare relative slope and visible skyline.
2. Apply this acceptance test. Check vertical datum, pixel resolution and rough camera view rather than claiming exact height.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check vertical datum, pixel resolution and rough camera view rather than claiming exact height. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check a second terrain profile or independent image viewpoint.

## Проверка совпадений

Check vertical datum, pixel resolution and rough camera view rather than claiming exact height.

## Ошибки и ограничения

DEM pixels can smooth steep terrain and built features.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["DEM pixels can smooth steep terrain and built features."]}
```
