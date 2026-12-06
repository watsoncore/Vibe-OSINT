---
name: geo-public-place-reverse-match
description: Validate a position-to-place candidate against authoritative addresses
  and coordinates.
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

Validate a position-to-place candidate against authoritative addresses and coordinates.

## Когда запускать

Scope the request to this question about a public subject. Validate a position-to-place candidate against authoritative addresses and coordinates.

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

1. Use a permitted reverse-geocoder for the exact point, then read the official public venue's own address and map record.
2. Apply this acceptance test. Match locality and venue role. Record point uncertainty and alternative plausible address matches.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match locality and venue role. Record point uncertainty and alternative plausible address matches. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare street naming against a national address register if the area has several names.

## Проверка совпадений

Match locality and venue role. Record point uncertainty and alternative plausible address matches.

## Ошибки и ограничения

Geocoders can return the nearest feature even when the point lies outside it.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Geocoders can return the nearest feature even when the point lies outside it."]}
```
