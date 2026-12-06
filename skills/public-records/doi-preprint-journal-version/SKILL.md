---
name: doi-preprint-journal-version
description: Link a public preprint and version of record with verified identifiers.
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

Link a public preprint and version of record with verified identifiers.

## Когда запускать

Scope the request to this question about a public subject. Link a public preprint and version of record with verified identifiers.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare DOI relations such as is-preprint-of and official repository version statements.
2. Apply this acceptance test. Require an explicit link or precise metadata match with date and author order, then mark the confidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require an explicit link or precise metadata match with date and author order, then mark the confidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare findings only after checking the version used by each citation.

## Проверка совпадений

Require an explicit link or precise metadata match with date and author order, then mark the confidence.

## Ошибки и ограничения

A preprint title can change during review.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A preprint DOI and the journal DOI claimed to correspond to it"}
```

```json
{"evidence": [], "limitations": ["A preprint title can change during review."]}
```
