---
name: wikidata-sitelink-language-mismatch
description: Verify two public language pages refer to the same concept.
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

Verify two public language pages refer to the same concept.

## Когда запускать

Scope the request to this question about a public subject. Verify two public language pages refer to the same concept.

## Входные данные

`subject` is a public indicator, code, document number, geographic area or exact historical event ID. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `browser`, `world-bank-api`, `wikidata`.

- [Primary documentation 1](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information)
- [Primary documentation 2](https://www.wikidata.org/wiki/Wikidata:Data_access)
- [Primary documentation 3](https://www.federalregister.gov/developers/documentation/api/v1)
- [Primary documentation 4](https://earthquake.usgs.gov/fdsnws/event/1/)

## Порядок исследования

1. Inspect interlanguage links and central QID, then compare scope of both articles.
2. Apply this acceptance test. Check actual subject rather than relying on translation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check actual subject rather than relying on translation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open articles' separate references to identify original sources.

## Проверка совпадений

Check actual subject rather than relying on translation.

## Ошибки и ограничения

Sitelinks can lag article merges or splits.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Wikidata Q42 and its English sitelink or chosen statement with references"}
```

```json
{"evidence": [], "limitations": ["Sitelinks can lag article merges or splits."]}
```
