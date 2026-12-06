---
name: geo-buildings-shadow-baseline
description: Compare shadow geometry at a documented public landmark to a claimed
  time window.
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

Compare shadow geometry at a documented public landmark to a claimed time window.

## Когда запускать

Scope the request to this question about a public subject. Compare shadow geometry at a documented public landmark to a claimed time window.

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

1. Verify local date/time zone and solar azimuth/elevation using a public solar position tool, then compare known vertical references.
2. Apply this acceptance test. Give a time interval that accounts for camera tilt and terrain slope. Confirm direction rather than relying on shadow length alone.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Give a time interval that accounts for camera tilt and terrain slope. Confirm direction rather than relying on shadow length alone. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check weather or a second image from the same public event.

## Проверка совпадений

Give a time interval that accounts for camera tilt and terrain slope. Confirm direction rather than relying on shadow length alone.

## Ошибки и ограничения

Reflections and artificial lighting can look like shadows.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Reflections and artificial lighting can look like shadows."]}
```
