---
name: wikidata-reference-quality
description: Check whether an exact claim has a usable primary reference.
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

Check whether an exact claim has a usable primary reference.

## Когда запускать

Scope the request to this question about a public subject. Check whether an exact claim has a usable primary reference.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Open the QID statement and inspect reference URL, stated-in source, qualifier and retrieval date.
2. Apply this acceptance test. Validate linked material independently before citing factual support.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Validate linked material independently before citing factual support. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find canonical reference identifier if link was removed.

## Проверка совпадений

Validate linked material independently before citing factual support.

## Ошибки и ограничения

A statement may contain no usable citation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Wikidata Q42 and its English sitelink or chosen statement with references"}
```

```json
{"evidence": [], "limitations": ["A statement may contain no usable citation."]}
```
