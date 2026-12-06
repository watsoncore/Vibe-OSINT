---
name: wikidata-external-id-crosswalk
description: Link a public organization QID to the external registry identifier asserted
  for it.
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

Link a public organization QID to the external registry identifier asserted for it.

## Когда запускать

Scope the request to this question about a public subject. Link a public organization QID to the external registry identifier asserted for it.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read property, identifier value, formatting URL and reference.
2. Apply this acceptance test. Require primary registry record to match identity and jurisdiction independently.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require primary registry record to match identity and jurisdiction independently. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Search external authority for previously merged records.

## Проверка совпадений

Require primary registry record to match identity and jurisdiction independently.

## Ошибки и ограничения

Community assertions can be stale.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Wikidata Q42 and its English sitelink or chosen statement with references"}
```

```json
{"evidence": [], "limitations": ["Community assertions can be stale."]}
```
