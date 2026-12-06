---
name: geo-landmark-bearing-pair
description: Locate a public scene by intersecting bearings from distinctive fixed
  landmarks.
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

Locate a public scene by intersecting bearings from distinctive fixed landmarks.

## Когда запускать

Scope the request to this question about a public subject. Locate a public scene by intersecting bearings from distinctive fixed landmarks.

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

1. Mark each public landmark on an official map. Estimate compass bearing from horizon cues and compare a second landmark's relative position.
2. Apply this acceptance test. Require at least two independent fixed features and document alternate viewpoints with measurement uncertainty.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require at least two independent fixed features and document alternate viewpoints with measurement uncertainty. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check historic imagery for changed structures around the predicted view.

## Проверка совпадений

Require at least two independent fixed features and document alternate viewpoints with measurement uncertainty.

## Ошибки и ограничения

Wide-angle lenses and mirrored images can distort visual bearings.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Wide-angle lenses and mirrored images can distort visual bearings."]}
```
