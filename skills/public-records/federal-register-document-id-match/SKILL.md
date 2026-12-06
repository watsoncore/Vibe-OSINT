---
name: federal-register-document-id-match
description: Locate exact US Federal Register document by publication number.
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

Locate exact US Federal Register document by publication number.

## Когда запускать

Scope the request to this question about a public subject. Locate exact US Federal Register document by publication number.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Open the official API detail for the exact document number; match agency and publication date.
2. Apply this acceptance test. Distinguish publication number, docket ID and RIN fields before joining.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish publication number, docket ID and RIN fields before joining. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow linked authenticated PDF when available.

## Проверка совпадений

Distinguish publication number, docket ID and RIN fields before joining.

## Ошибки и ограничения

Several documents in a matter share a docket.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Federal Register document number 2024-12240, or its primary citation when checking the comment window"}
```

```json
{"evidence": [], "limitations": ["Several documents in a matter share a docket."]}
```
