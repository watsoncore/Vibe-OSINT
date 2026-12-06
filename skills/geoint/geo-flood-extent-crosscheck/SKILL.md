---
name: geo-flood-extent-crosscheck
description: Check a reported inundation boundary against independent imagery.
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

Check a reported inundation boundary against independent imagery.

## Когда запускать

Scope the request to this question about a public subject. Check a reported inundation boundary against independent imagery.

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

1. Compare pre-event and event-date imagery with an official inundation map and quality masks or radar context.
2. Apply this acceptance test. Separate open-water detection, shadow and mapped hazard boundary; require a matching date window.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate open-water detection, shadow and mapped hazard boundary; require a matching date window. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check river gauge observations and official incident timeline.

## Проверка совпадений

Separate open-water detection, shadow and mapped hazard boundary; require a matching date window.

## Ошибки и ограничения

Optical and radar data measure different proxies and coverage.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Optical and radar data measure different proxies and coverage."]}
```
