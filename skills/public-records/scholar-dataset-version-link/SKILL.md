---
name: scholar-dataset-version-link
description: Establish the exact dataset version cited by a publication.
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

Establish the exact dataset version cited by a publication.

## Когда запускать

Scope the request to this question about a public subject. Establish the exact dataset version cited by a publication.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read the data availability statement, follow a DataCite version DOI and inspect IsVersionOf or version-specific metadata.
2. Apply this acceptance test. Keep version DOI and concept DOI separate. Compare release timestamps with the methods section.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep version DOI and concept DOI separate. Compare release timestamps with the methods section. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read the version-specific landing page and associated checksum if available.

## Проверка совпадений

Keep version DOI and concept DOI separate. Compare release timestamps with the methods section.

## Ошибки и ограничения

Concept DOI pages can default to a version newer than the one used.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "DataCite DOI 10.5281/zenodo.1003150 and its related identifiers"}
```

```json
{"evidence": [], "limitations": ["Concept DOI pages can default to a version newer than the one used."]}
```
