---
name: openalex-oa-version-location
description: Verify which version of a work is at a published open-access location.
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

Verify which version of a work is at a published open-access location.

## Когда запускать

Scope the request to this question about a public subject. Verify which version of a work is at a published open-access location.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Compare OpenAlex locations and OA status, then open the allowed source and read the version label.
2. Apply this acceptance test. Check published or accepted version alongside license and repository accession.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check published or accepted version alongside license and repository accession. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow a version-of-record DOI to compare timestamps and revisions.

## Проверка совпадений

Check published or accepted version alongside license and repository accession.

## Ошибки и ограничения

An accessible browser page does not itself confer redistribution rights.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "10.1038/nature14539"}
```

```json
{"evidence": [], "limitations": ["An accessible browser page does not itself confer redistribution rights."]}
```
