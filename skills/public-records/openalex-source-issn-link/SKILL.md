---
name: openalex-source-issn-link
description: Match an indexed source to an exact journal ISSN-L rather than a similar
  title.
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

Match an indexed source to an exact journal ISSN-L rather than a similar title.

## Когда запускать

Scope the request to this question about a public subject. Match an indexed source to an exact journal ISSN-L rather than a similar title.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read OpenAlex source identifiers for issn_l and issn and compare the publisher or ISSN register entries.
2. Apply this acceptance test. Check print and electronic ISSN relationships, and document title changes.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check print and electronic ISSN relationships, and document title changes. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look for successor or predecessor titles in an official catalog.

## Проверка совпадений

Check print and electronic ISSN relationships, and document title changes.

## Ошибки и ограничения

Different publication series can use near-identical names.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Different publication series can use near-identical names."]}
```
