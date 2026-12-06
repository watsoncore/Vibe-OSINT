---
name: doi-isbn-edition-bridge
description: Link a DOI for a book or chapter to the right ISBN edition.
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

Link a DOI for a book or chapter to the right ISBN edition.

## Когда запускать

Scope the request to this question about a public subject. Link a DOI for a book or chapter to the right ISBN edition.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read Crossref ISBN and isbn-type plus container-title, then compare against a national library catalog.
2. Apply this acceptance test. Distinguish print and electronic editions and verify the chapter's host title.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish print and electronic editions and verify the chapter's host title. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Search the publisher edition page or collection identifier.

## Проверка совпадений

Distinguish print and electronic editions and verify the chapter's host title.

## Ошибки и ограничения

A book DOI and a chapter DOI describe different citation units.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A scholarly monograph DOI and the ISBN printed alongside its designated edition"}
```

```json
{"evidence": [], "limitations": ["A book DOI and a chapter DOI describe different citation units."]}
```
