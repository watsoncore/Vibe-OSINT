---
name: geo-sentinel-cloud-coverage
description: Explain whether apparent ground absence can be verified in a selected
  Sentinel scene.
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

Explain whether apparent ground absence can be verified in a selected Sentinel scene.

## Когда запускать

Scope the request to this question about a public subject. Explain whether apparent ground absence can be verified in a selected Sentinel scene.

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

1. Inspect acquisition and QA/cloud masks for the exact place, not only scene-level cloud percentage.
2. Apply this acceptance test. Capture whether cloud, shadow or no-data intersects the actual area before drawing a conclusion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Capture whether cloud, shadow or no-data intersects the actual area before drawing a conclusion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Select a nearby cloud-free acquisition and compare same band combination.

## Проверка совпадений

Capture whether cloud, shadow or no-data intersects the actual area before drawing a conclusion.

## Ошибки и ограничения

Cloud percentage for the full tile can misrepresent local conditions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A Sentinel-2 L2A collection item covering Tower Bridge and its acquisition date"}
```

```json
{"evidence": [], "limitations": ["Cloud percentage for the full tile can misrepresent local conditions."]}
```
