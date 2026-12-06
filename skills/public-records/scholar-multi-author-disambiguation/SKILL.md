---
name: scholar-multi-author-disambiguation
description: Distinguish authors whose citation abbreviations collide.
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

Distinguish authors whose citation abbreviations collide.

## Когда запускать

Scope the request to this question about a public subject. Distinguish authors whose citation abbreviations collide.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare full display names, organization affiliations as of publication and identifiers on the exact works.
2. Apply this acceptance test. Use a DOI-linked ORCID or direct authorship statement for confirmation; record candidates if identifiers are absent.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use a DOI-linked ORCID or direct authorship statement for confirmation; record candidates if identifiers are absent. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check another publication that contains an authoritative identifier cross-reference.

## Проверка совпадений

Use a DOI-linked ORCID or direct authorship statement for confirmation; record candidates if identifiers are absent.

## Ошибки и ограничения

An institutional affiliation alone may be shared by multiple authors.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["An institutional affiliation alone may be shared by multiple authors."]}
```
