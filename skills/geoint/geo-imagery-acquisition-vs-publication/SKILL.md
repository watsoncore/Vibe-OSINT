---
name: geo-imagery-acquisition-vs-publication
description: Distinguish when satellite imagery was taken from when it appeared online.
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

Distinguish when satellite imagery was taken from when it appeared online.

## Когда запускать

Scope the request to this question about a public subject. Distinguish when satellite imagery was taken from when it appeared online.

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

1. Open Copernicus Browser product description and record sensing start/end plus processing date.
2. Apply this acceptance test. Match individual product ID and orbital tile; distinguish mosaic imagery dates.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match individual product ID and orbital tile; distinguish mosaic imagery dates. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect the source product's footprint and adjacent acquisitions.

## Проверка совпадений

Match individual product ID and orbital tile; distinguish mosaic imagery dates.

## Ошибки и ограничения

Processing and publication can lag acquisition substantially.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Processing and publication can lag acquisition substantially."]}
```
