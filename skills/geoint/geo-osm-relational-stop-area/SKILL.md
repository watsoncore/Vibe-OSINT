---
name: geo-osm-relational-stop-area
description: Reconcile a public station point with its stop-area and station complex
  map records.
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

Reconcile a public station point with its stop-area and station complex map records.

## Когда запускать

Scope the request to this question about a public subject. Reconcile a public station point with its stop-area and station complex map records.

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

1. Inspect OSM relation members, roles and route_ref, then compare the official transit stop identifier.
2. Apply this acceptance test. Keep entrance nodes, platforms and station grouping as separate entities.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep entrance nodes, platforms and station grouping as separate entities. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the agency GTFS stop ID for route service verification.

## Проверка совпадений

Keep entrance nodes, platforms and station grouping as separate entities.

## Ошибки и ограничения

Volunteer map relations may be incomplete or out of date.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Volunteer map relations may be incomplete or out of date."]}
```
