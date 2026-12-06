---
name: public-gazetteer-name-id-proof
description: Verify an official public geographic identifier behind a widely reused
  place name.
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

Verify an official public geographic identifier behind a widely reused place name.

## Когда запускать

Scope the request to this question about a public subject. Verify an official public geographic identifier behind a widely reused place name.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Read national gazetteer entry and compare status, locality and feature type with the public source.
2. Apply this acceptance test. Require the same official ID before merging duplicate-looking names.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require the same official ID before merging duplicate-looking names. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check historical alternate place names and date intervals.

## Проверка совпадений

Require the same official ID before merging duplicate-looking names.

## Ошибки и ограничения

Features can share a name within one region.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["Features can share a name within one region."]}
```
