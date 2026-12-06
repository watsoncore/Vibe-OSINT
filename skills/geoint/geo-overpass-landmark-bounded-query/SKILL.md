---
name: geo-overpass-landmark-bounded-query
description: Retrieve a known public landmark type in a small documented bounding
  box.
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

Retrieve a known public landmark type in a small documented bounding box.

## Когда запускать

Scope the request to this question about a public subject. Retrieve a known public landmark type in a small documented bounding box.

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

1. Use Overpass Turbo with a narrow bbox, a public feature tag and output limited to candidate metadata.
2. Apply this acceptance test. Cross-check OSM element type and ID, exact tag and known bounds before opening candidate maps.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Cross-check OSM element type and ID, exact tag and known bounds before opening candidate maps. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify the top candidate via the official municipal landmark listing.

## Проверка совпадений

Cross-check OSM element type and ID, exact tag and known bounds before opening candidate maps.

## Ошибки и ограничения

Coverage depends on mapping and some landmarks exist as relations rather than points.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Coverage depends on mapping and some landmarks exist as relations rather than points."]}
```
