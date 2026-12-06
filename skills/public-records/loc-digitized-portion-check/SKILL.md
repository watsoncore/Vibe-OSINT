---
name: loc-digitized-portion-check
description: Verify whether a digital catalog item exposes the whole original volume.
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

Verify whether a digital catalog item exposes the whole original volume.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a digital catalog item exposes the whole original volume.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Compare catalog extent statement, online images and pages enumeration.
2. Apply this acceptance test. Record first/last available page and missing inserts before making a completeness claim.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record first/last available page and missing inserts before making a completeness claim. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check a second authorized digitization if pages are missing.

## Проверка совпадений

Record first/last available page and missing inserts before making a completeness claim.

## Ошибки и ограничения

Selection and digitization practices vary across collections.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["Selection and digitization practices vary across collections."]}
```
