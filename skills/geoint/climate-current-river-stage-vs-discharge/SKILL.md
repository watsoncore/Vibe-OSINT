---
name: climate-current-river-stage-vs-discharge
description: Verify unit and station context of a public river measurement.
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

Verify unit and station context of a public river measurement.

## Когда запускать

Scope the request to this question about a public subject. Verify unit and station context of a public river measurement.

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

1. Open USGS water station metadata and selected parameter; compare stage in length vs discharge in volume/time.
2. Apply this acceptance test. Keep station datum and observation revisions. Distinguish derived rating curves.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep station datum and observation revisions. Distinguish derived rating curves. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check gauge-specific official flood thresholds if referenced.

## Проверка совпадений

Keep station datum and observation revisions. Distinguish derived rating curves.

## Ошибки и ограничения

Gauge stage is relative to that site's datum.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "USGS monitoring station 01646500, with gage height and discharge observations"}
```

```json
{"evidence": [], "limitations": ["Gauge stage is relative to that site's datum."]}
```
