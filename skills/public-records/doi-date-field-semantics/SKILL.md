---
name: doi-date-field-semantics
description: Distinguish a work's created, deposited, published-online and print dates.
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

Distinguish a work's created, deposited, published-online and print dates.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a work's created, deposited, published-online and print dates.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read Crossref message date fields and check the earliest online date against the publisher issue.
2. Apply this acceptance test. Note which date has day-level precision. Keep indexed and created metadata dates out of chronology of publication.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Note which date has day-level precision. Keep indexed and created metadata dates out of chronology of publication. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare an archived publisher page if a date decision matters.

## Проверка совпадений

Note which date has day-level precision. Keep indexed and created metadata dates out of chronology of publication.

## Ошибки и ограничения

A work can have separate early view and issue assignments.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["A work can have separate early view and issue assignments."]}
```
