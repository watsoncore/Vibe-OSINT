---
name: doi-funder-grant-match
description: Verify the source and syntax of a reported research award ID.
version: 1.0.0
category: public-records
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - crossref
  - openalex
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Verify the source and syntax of a reported research award ID.

## Когда запускать

Scope the request to this question about a public subject. Verify the source and syntax of a reported research award ID.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read funder and award fields from Crossref and the article funding statement. Follow the awarding agency's public search.
2. Apply this acceptance test. Normalize award punctuation and require matching program and agency namespace.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Normalize award punctuation and require matching program and agency namespace. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the linked grant record period and project title.

## Проверка совпадений

Normalize award punctuation and require matching program and agency namespace.

## Ошибки и ограничения

A paper can acknowledge support that funded only one co-author.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["A paper can acknowledge support that funded only one co-author."]}
```
