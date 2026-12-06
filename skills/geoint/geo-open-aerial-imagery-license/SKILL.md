---
name: geo-open-aerial-imagery-license
description: Verify acquisition date, geographic footprint and reuse terms of a public
  aerial mosaic.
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

Verify acquisition date, geographic footprint and reuse terms of a public aerial mosaic.

## Когда запускать

Scope the request to this question about a public subject. Verify acquisition date, geographic footprint and reuse terms of a public aerial mosaic.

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

1. Read OpenAerialMap item metadata through its source catalog before opening the imagery tile.
2. Apply this acceptance test. Require acquisition date and producer provenance; distinguish source license from tile service terms.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require acquisition date and producer provenance; distinguish source license from tile service terms. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the imagery footprint and original dataset citation for reuse.

## Проверка совпадений

Require acquisition date and producer provenance; distinguish source license from tile service terms.

## Ошибки и ограничения

Some mosaics combine observations from different dates.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Some mosaics combine observations from different dates."]}
```
