---
name: openalex-topic-classification-review
description: Validate whether an automated topic label actually fits a public work.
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

Validate whether an automated topic label actually fits a public work.

## Когда запускать

Scope the request to this question about a public subject. Validate whether an automated topic label actually fits a public work.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare the OpenAlex topic score or label with the title, abstract and keywords of the exact source.
2. Apply this acceptance test. Record the automated category as a machine assertion until the source supports it.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record the automated category as a machine assertion until the source supports it. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect the source's own discipline keywords for alternative classification.

## Проверка совпадений

Record the automated category as a machine assertion until the source supports it.

## Ошибки и ограничения

Index topics are inferred and can change with model revisions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Index topics are inferred and can change with model revisions."]}
```
