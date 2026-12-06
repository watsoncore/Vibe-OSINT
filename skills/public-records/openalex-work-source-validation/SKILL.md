---
name: openalex-work-source-validation
description: Reconcile an OpenAlex work record with its canonical publication source.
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

Reconcile an OpenAlex work record with its canonical publication source.

## Когда запускать

Scope the request to this question about a public subject. Reconcile an OpenAlex work record with its canonical publication source.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Look up the work by DOI using OpenAlex. Inspect primary_location, locations and ids.
2. Apply this acceptance test. Require the DOI and actual title match and distinguish repository locations from the primary publishing source.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require the DOI and actual title match and distinguish repository locations from the primary publishing source. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the publisher record and a permitted repository copy separately.

## Проверка совпадений

Require the DOI and actual title match and distinguish repository locations from the primary publishing source.

## Ошибки и ограничения

Some works have multiple copies and one normalized OpenAlex ID.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Some works have multiple copies and one normalized OpenAlex ID."]}
```
