---
name: geo-false-colour-band-check
description: Verify whether a satellite colour claim reflects measured bands or a
  display composite.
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

Verify whether a satellite colour claim reflects measured bands or a display composite.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a satellite colour claim reflects measured bands or a display composite.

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

1. Read spectral band setup and processing level, then compare true colour and labelled false-colour versions.
2. Apply this acceptance test. Identify which channels encode NIR, red or SWIR and preserve the display settings.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Identify which channels encode NIR, red or SWIR and preserve the display settings. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check a surface reflectance or water index product if relevant.

## Проверка совпадений

Identify which channels encode NIR, red or SWIR and preserve the display settings.

## Ошибки и ограничения

False-colour appearance alone does not establish material identity.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["False-colour appearance alone does not establish material identity."]}
```
