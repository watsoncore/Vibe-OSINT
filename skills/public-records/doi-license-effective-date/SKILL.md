---
name: doi-license-effective-date
description: Verify the registered license terms associated with a version of a paper.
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

Verify the registered license terms associated with a version of a paper.

## Когда запускать

Scope the request to this question about a public subject. Verify the registered license terms associated with a version of a paper.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Read Crossref license.url, start and content-version and compare it with the article license text.
2. Apply this acceptance test. Record the version and license start date. Separate deposit license from the final PDF's license.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record the version and license start date. Separate deposit license from the final PDF's license. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the official license URL for its scope and terms.

## Проверка совпадений

Record the version and license start date. Separate deposit license from the final PDF's license.

## Ошибки и ограничения

Repository and publisher versions can have different licenses.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["Repository and publisher versions can have different licenses."]}
```
