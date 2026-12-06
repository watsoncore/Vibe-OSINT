---
name: doi-publication-type-audit
description: Check whether a source is a proceedings paper, posted content, chapter
  or journal article.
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

Check whether a source is a proceedings paper, posted content, chapter or journal article.

## Когда запускать

Scope the request to this question about a public subject. Check whether a source is a proceedings paper, posted content, chapter or journal article.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read Crossref type and subtype if available, then open the publisher record for the venue.
2. Apply this acceptance test. Use type plus the primary venue to resolve conflicts with the citing site's description.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use type plus the primary venue to resolve conflicts with the citing site's description. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the collection or proceedings parent for the event date.

## Проверка совпадений

Use type plus the primary venue to resolve conflicts with the citing site's description.

## Ошибки и ограничения

Depositors may choose broad type labels.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Depositors may choose broad type labels."]}
```
