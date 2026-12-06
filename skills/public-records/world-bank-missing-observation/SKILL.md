---
name: world-bank-missing-observation
description: Identify whether an indicator value is zero or missing.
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

Identify whether an indicator value is zero or missing.

## Когда запускать

Scope the request to this question about a public subject. Identify whether an indicator value is zero or missing.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Read JSON value, period and last-updated fields without filling nulls.
2. Apply this acceptance test. Represent null and zero distinctly in the evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Represent null and zero distinctly in the evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check an official national publication for missing years.

## Проверка совпадений

Represent null and zero distinctly in the evidence.

## Ошибки и ограничения

Gaps can reflect survey cadence.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "WLD GDP (current US$)"}
```

```json
{"evidence": [], "limitations": ["Gaps can reflect survey cadence."]}
```
