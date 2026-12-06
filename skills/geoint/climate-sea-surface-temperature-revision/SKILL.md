---
name: climate-sea-surface-temperature-revision
description: Verify published sea surface temperature from the documented product
  rather than a screenshot color.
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

Verify published sea surface temperature from the documented product rather than a screenshot color.

## Когда запускать

Scope the request to this question about a public subject. Verify published sea surface temperature from the documented product rather than a screenshot color.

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

1. Read exact public product, date, spatial pixel and quality flags from API or documented download.
2. Apply this acceptance test. Record sea surface vs air temperature and analysis/retrieval differences.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record sea surface vs air temperature and analysis/retrieval differences. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check in-situ buoy or official dataset metadata.

## Проверка совпадений

Record sea surface vs air temperature and analysis/retrieval differences.

## Ошибки и ограничения

Cloud masking and gridding can hide or smooth peaks.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public meteorological station ID and UTC date range"}
```

```json
{"evidence": [], "limitations": ["Cloud masking and gridding can hide or smooth peaks."]}
```
