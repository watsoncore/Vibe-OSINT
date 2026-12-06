---
name: geo-shoreline-tide-control
description: Assess a shoreline change using comparable tidal and imagery conditions.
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

Assess a shoreline change using comparable tidal and imagery conditions.

## Когда запускать

Scope the request to this question about a public subject. Assess a shoreline change using comparable tidal and imagery conditions.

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

1. Check local gauge tide windows, image acquisition time and shoreline reference, then compare images near similar tide.
2. Apply this acceptance test. Require consistent datum and distinguish beach width from actual long-term boundary movement.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require consistent datum and distinguish beach width from actual long-term boundary movement. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check agency shoreline surveys with mapped uncertainty.

## Проверка совпадений

Require consistent datum and distinguish beach width from actual long-term boundary movement.

## Ошибки и ограничения

Storm surges and seasonal beach profiles can cause short-term shifts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Storm surges and seasonal beach profiles can cause short-term shifts."]}
```
