---
name: geo-public-transit-service-calendar
description: Validate whether a public transit service is scheduled to run on a specific
  date.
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

Validate whether a public transit service is scheduled to run on a specific date.

## Когда запускать

Scope the request to this question about a public subject. Validate whether a public transit service is scheduled to run on a specific date.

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

1. Read the agency's official timetable or GTFS calendar and exceptions for route and service ID.
2. Apply this acceptance test. Check local holiday exceptions, time zone and direction; avoid interpreting the schedule as actual vehicle tracking.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check local holiday exceptions, time zone and direction; avoid interpreting the schedule as actual vehicle tracking. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Consult published historical service alerts for date-specific disruptions.

## Проверка совпадений

Check local holiday exceptions, time zone and direction; avoid interpreting the schedule as actual vehicle tracking.

## Ошибки и ограничения

GTFS service date can include trips after midnight.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public GTFS stop ID with a scheduled service date and agency timezone"}
```

```json
{"evidence": [], "limitations": ["GTFS service date can include trips after midnight."]}
```
