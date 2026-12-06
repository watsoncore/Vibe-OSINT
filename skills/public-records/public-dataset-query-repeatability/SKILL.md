---
name: public-dataset-query-repeatability
description: Verify a public data selection can be reproduced.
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

Verify a public data selection can be reproduced.

## Когда запускать

Scope the request to this question about a public subject. Verify a public data selection can be reproduced.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Save filters, dimensions, dataset version and exact API URL; repeat on the same vintage.
2. Apply this acceptance test. Compare unique identifiers rather than assuming order is stable.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare unique identifiers rather than assuming order is stable. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Preserve source contract and exact series keys.

## Проверка совпадений

Compare unique identifiers rather than assuming order is stable.

## Ошибки и ограничения

Mutable services can revise historical values without changing URLs.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official indicator release with a source table, version, period and published series definition"}
```

```json
{"evidence": [], "limitations": ["Mutable services can revise historical values without changing URLs."]}
```
