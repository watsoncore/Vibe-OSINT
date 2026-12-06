---
name: doi-retraction-notice-link
description: Establish whether the publisher formally retracted a work.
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

Establish whether the publisher formally retracted a work.

## Когда запускать

Scope the request to this question about a public subject. Establish whether the publisher formally retracted a work.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Check the Crossmark or publisher notice attached to the DOI and capture the notice's own accession.
2. Apply this acceptance test. Separate editorial expressions of concern, corrections and formal retractions.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate editorial expressions of concern, corrections and formal retractions. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check an index record and its update date against the primary notice.

## Проверка совпадений

Separate editorial expressions of concern, corrections and formal retractions.

## Ошибки и ограничения

A mirror's red warning may lag the actual publisher.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A publisher's public retraction notice DOI and the original DOI named in it"}
```

```json
{"evidence": [], "limitations": ["A mirror's red warning may lag the actual publisher."]}
```
