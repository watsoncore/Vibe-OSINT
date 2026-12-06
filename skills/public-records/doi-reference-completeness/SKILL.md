---
name: doi-reference-completeness
description: Measure whether a DOI record contains machine-readable references.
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

Measure whether a DOI record contains machine-readable references.

## Когда запускать

Scope the request to this question about a public subject. Measure whether a DOI record contains machine-readable references.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Fetch Crossref work, compare reference-count and the actual reference array with the printed bibliography.
2. Apply this acceptance test. Treat omitted or unstructured references as unavailable rather than counting them as absent citations.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat omitted or unstructured references as unavailable rather than counting them as absent citations. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the reported reference DOI for exact identity and related records.

## Проверка совпадений

Treat omitted or unstructured references as unavailable rather than counting them as absent citations.

## Ошибки и ограничения

Publisher deposit policies and entitlement affect reference visibility.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Publisher deposit policies and entitlement affect reference visibility."]}
```
