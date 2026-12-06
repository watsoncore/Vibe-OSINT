---
name: scholar-bibliographic-page-vs-number
description: Disambiguate a page range from an electronic article identifier.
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

Disambiguate a page range from an electronic article identifier.

## Когда запускать

Scope the request to this question about a public subject. Disambiguate a page range from an electronic article identifier.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare Crossref page or article-number with the issue table of contents and PDF header.
2. Apply this acceptance test. Store the publisher's article ID and count PDF pages separately from printed page range.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Store the publisher's article ID and count PDF pages separately from printed page range. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use volume, issue and DOI in the full citation.

## Проверка совпадений

Store the publisher's article ID and count PDF pages separately from printed page range.

## Ошибки и ограничения

Some citation styles print article numbers in the same position as pages.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Some citation styles print article numbers in the same position as pages."]}
```
