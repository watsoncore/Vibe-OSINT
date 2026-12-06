---
name: climate-fires-perimeter-vs-hotspot
description: Distinguish a modeled or official incident perimeter from thermal observations.
version: 1.0.0
category: geoint
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - noaa-data
  - nasa-worldview
  - usgs
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Distinguish a modeled or official incident perimeter from thermal observations.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a modeled or official incident perimeter from thermal observations.

## Входные данные

`subject` is a public station, product, geographic area or officially documented event. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `noaa-data`, `nasa-worldview`, `usgs`.

- [Primary documentation 1](https://www.ncei.noaa.gov/access)
- [Primary documentation 2](https://worldview.earthdata.nasa.gov/)
- [Primary documentation 3](https://www.usgs.gov/tools/earthexplorer)
- [Primary documentation 4](https://browser.dataspace.copernicus.eu/)
- [Primary documentation 5](https://www.wmo.int/)

## Порядок исследования

1. Compare cited perimeter's release time and source against NASA FIRMS point detections.
2. Apply this acceptance test. A point observation and a boundary describe different geometries; record both.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. A point observation and a boundary describe different geometries; record both. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify current perimeter revision in the official incident portal.

## Проверка совпадений

A point observation and a boundary describe different geometries; record both.

## Ошибки и ограничения

Hotspot locations can be displaced by resolution or clouds.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NASA Worldview public imagery layer and UTC observation date for a documented regional event"}
```

```json
{"evidence": [], "limitations": ["Hotspot locations can be displaced by resolution or clouds."]}
```
