---
name: geo-coordinates-axis-order
description: Detect a latitude-longitude swap in a public dataset record.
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

Detect a latitude-longitude swap in a public dataset record.

## Когда запускать

Scope the request to this question about a public subject. Detect a latitude-longitude swap in a public dataset record.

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

1. Read dataset CRS metadata and input field order, plot both interpretations if needed and check authoritative known bounds.
2. Apply this acceptance test. Require public landmark coordinates falling within the stated administrative polygon.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require public landmark coordinates falling within the stated administrative polygon. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare GeoJSON order and the CRS authority's axis definition.

## Проверка совпадений

Require public landmark coordinates falling within the stated administrative polygon.

## Ошибки и ограничения

Both swapped coordinates may be plausible in different countries.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Both swapped coordinates may be plausible in different countries."]}
```
