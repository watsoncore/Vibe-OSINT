---
name: doi-correction-link
description: Find the official correction notice connected to a work.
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

Find the official correction notice connected to a work.

## Когда запускать

Scope the request to this question about a public subject. Find the official correction notice connected to a work.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read Crossref relation and update-to metadata where present, and inspect the publisher landing page for corrections.
2. Apply this acceptance test. Check that the notice explicitly cites the original DOI and read the parts changed.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check that the notice explicitly cites the original DOI and read the parts changed. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the correction DOI as a separate document with its own date.

## Проверка совпадений

Check that the notice explicitly cites the original DOI and read the parts changed.

## Ошибки и ограничения

A publisher can omit relations in registration metadata.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A publisher's public correction notice DOI and the corrected article DOI"}
```

```json
{"evidence": [], "limitations": ["A publisher can omit relations in registration metadata."]}
```
