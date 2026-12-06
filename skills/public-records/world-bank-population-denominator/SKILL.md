---
name: world-bank-population-denominator
description: Validate the denominator of a per-capita indicator claim.
version: 1.0.0
category: public-records
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - browser
  - world-bank-api
  - wikidata
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Validate the denominator of a per-capita indicator claim.

## Когда запускать

Scope the request to this question about a public subject. Validate the denominator of a per-capita indicator claim.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Fetch aggregate and population series for the exact same economy, year and source vintage.
2. Apply this acceptance test. Recompute with decimal precision and preserve differences from advertised ratio.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Recompute with decimal precision and preserve differences from advertised ratio. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check alternatives such as midyear or resident population definitions.

## Проверка совпадений

Recompute with decimal precision and preserve differences from advertised ratio.

## Ошибки и ограничения

Aggregate and population revisions can be asynchronous.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "WLD GDP (current US$)"}
```

```json
{"evidence": [], "limitations": ["Aggregate and population revisions can be asynchronous."]}
```
