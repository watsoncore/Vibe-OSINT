---
name: loc-rights-statement-vs-access
description: Verify the rights and access note attached to a public archival image.
version: 1.0.0
category: public-records
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - loc-api
  - nara-catalog
  - iiif
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Verify the rights and access note attached to a public archival image.

## Когда запускать

Scope the request to this question about a public subject. Verify the rights and access note attached to a public archival image.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Read the item's rights advisory and collection-wide rights terms separately.
2. Apply this acceptance test. Record applicable licensing URL and any item-specific notice.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record applicable licensing URL and any item-specific notice. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the stated source rights vocabulary when needed.

## Проверка совпадений

Record applicable licensing URL and any item-specific notice.

## Ошибки и ограничения

Access through a public viewer is not a license grant.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["Access through a public viewer is not a license grant."]}
```
