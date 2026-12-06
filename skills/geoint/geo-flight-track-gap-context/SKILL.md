---
name: geo-flight-track-gap-context
description: Interpret missing ADS-B track portions for a permitted historical public
  flight question.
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

Interpret missing ADS-B track portions for a permitted historical public flight question.

## Когда запускать

Scope the request to this question about a public subject. Interpret missing ADS-B track portions for a permitted historical public flight question.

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

1. Review OpenSky historical coverage and capture timestamps, then compare the specific official public route notice.
2. Apply this acceptance test. Treat missing observations as coverage gaps; require a reliable transponder match and time window for attribution.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat missing observations as coverage gaps; require a reliable transponder match and time window for attribution. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check airport public operations records where available.

## Проверка совпадений

Treat missing observations as coverage gaps; require a reliable transponder match and time window for attribution.

## Ошибки и ограничения

Receiver coverage and eligibility limit conclusions about absence.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A historical OpenSky public track and its declared sampling window for a known flight"}
```

```json
{"evidence": [], "limitations": ["Receiver coverage and eligibility limit conclusions about absence."]}
```
