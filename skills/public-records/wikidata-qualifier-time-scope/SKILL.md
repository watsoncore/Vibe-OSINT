---
name: wikidata-qualifier-time-scope
description: Read start/end qualifiers for a public entity relationship.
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

Read start/end qualifiers for a public entity relationship.

## Когда запускать

Scope the request to this question about a public subject. Read start/end qualifiers for a public entity relationship.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Inspect entity statement rank and temporal qualifiers, then open primary references.
2. Apply this acceptance test. Distinguish ranks and verify the relevant reporting interval.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish ranks and verify the relevant reporting interval. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare an organizational primary record for transition dates.

## Проверка совпадений

Distinguish ranks and verify the relevant reporting interval.

## Ошибки и ограничения

Missing end time does not establish a current relationship.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Wikidata Q42 and its English sitelink or chosen statement with references"}
```

```json
{"evidence": [], "limitations": ["Missing end time does not establish a current relationship."]}
```
