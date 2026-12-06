---
name: geo-wildfire-hotspot-uncertainty
description: Corroborate a public wildfire report with remote-sensing hotspot data.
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

Corroborate a public wildfire report with remote-sensing hotspot data.

## Когда запускать

Scope the request to this question about a public subject. Corroborate a public wildfire report with remote-sensing hotspot data.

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

1. Open NASA FIRMS or Worldview active-fire layer at the given date and inspect sensor, confidence and capture time.
2. Apply this acceptance test. Compare incident polygons and independent official notice rather than interpreting a detection as an exact perimeter.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare incident polygons and independent official notice rather than interpreting a detection as an exact perimeter. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review follow-up acquisitions for persistence and smoke movement.

## Проверка совпадений

Compare incident polygons and independent official notice rather than interpreting a detection as an exact perimeter.

## Ошибки и ограничения

Hotspots can include industrial heat sources or be missed through clouds.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Hotspots can include industrial heat sources or be missed through clouds."]}
```
