---
name: scholar-orcid-identifier-evidence
description: Verify that a public ORCID is asserted for a particular authorship.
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

Verify that a public ORCID is asserted for a particular authorship.

## Когда запускать

Scope the request to this question about a public subject. Verify that a public ORCID is asserted for a particular authorship.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare the ORCID in the publisher record with the ORCID attached to the DOI or work metadata.
2. Apply this acceptance test. Require exact canonical ORCID digits and the same authorship position. Avoid collecting private profile fields.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require exact canonical ORCID digits and the same authorship position. Avoid collecting private profile fields. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the authorized public works list for the DOI if needed.

## Проверка совпадений

Require exact canonical ORCID digits and the same authorship position. Avoid collecting private profile fields.

## Ошибки и ограничения

Names alone are insufficient, especially for transliterated names.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public ORCID profile ID and the DOI of a work cited by both the profile and publisher"}
```

```json
{"evidence": [], "limitations": ["Names alone are insufficient, especially for transliterated names."]}
```
