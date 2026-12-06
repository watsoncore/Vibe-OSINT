---
name: geo-road-layout-validation
description: Verify a public intersection identified from road topology rather than
  one matching sign.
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

Verify a public intersection identified from road topology rather than one matching sign.

## Когда запускать

Scope the request to this question about a public subject. Verify a public intersection identified from road topology rather than one matching sign.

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

1. Draw lane junction order, crossings and median geometry, then compare OpenStreetMap ways and an official road map.
2. Apply this acceptance test. Confirm turning geometry and adjacent permanent landmarks twice before attributing a location.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Confirm turning geometry and adjacent permanent landmarks twice before attributing a location. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare dated imagery if construction changed the junction.

## Проверка совпадений

Confirm turning geometry and adjacent permanent landmarks twice before attributing a location.

## Ошибки и ограничения

Map geometry and imagery dates can differ.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Map geometry and imagery dates can differ."]}
```
