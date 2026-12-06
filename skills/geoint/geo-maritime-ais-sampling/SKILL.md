---
name: geo-maritime-ais-sampling
description: Compare aggregate public vessel-activity observations against coverage
  constraints.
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

Compare aggregate public vessel-activity observations against coverage constraints.

## Когда запускать

Scope the request to this question about a public subject. Compare aggregate public vessel-activity observations against coverage constraints.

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

1. Open Global Fishing Watch activity methodology, filter by public regional dataset and relevant date scope, then inspect coverage.
2. Apply this acceptance test. Separate observed AIS activity, classification and data quality; avoid ongoing tracking of private targets.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate observed AIS activity, classification and data quality; avoid ongoing tracking of private targets. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check a published fisheries enforcement or annual statistics report.

## Проверка совпадений

Separate observed AIS activity, classification and data quality; avoid ongoing tracking of private targets.

## Ошибки и ограничения

Absence of transmitted AIS cannot establish absence from an area.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A published Global Fishing Watch vessel track and its dataset coverage note"}
```

```json
{"evidence": [], "limitations": ["Absence of transmitted AIS cannot establish absence from an area."]}
```
