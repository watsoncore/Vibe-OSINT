---
name: research-affiliation-date-scope
description: Verify that an institutional affiliation refers to the work date instead
  of the current profile.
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

Verify that an institutional affiliation refers to the work date instead of the current profile.

## Когда запускать

Scope the request to this question about a public subject. Verify that an institutional affiliation refers to the work date instead of the current profile.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare the work's deposited authorship institutions with the affiliation lines on the primary paper.
2. Apply this acceptance test. Use publication-date affiliation, preserve the organization ID and leave dual affiliations separate.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use publication-date affiliation, preserve the organization ID and leave dual affiliations separate. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect the institutional repository record of the same version.

## Проверка совпадений

Use publication-date affiliation, preserve the organization ID and leave dual affiliations separate.

## Ошибки и ограничения

Current profile data can change after the work was published.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Current profile data can change after the work was published."]}
```
