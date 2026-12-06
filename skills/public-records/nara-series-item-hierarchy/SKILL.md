---
name: nara-series-item-hierarchy
description: Verify a record's position within a National Archives series hierarchy.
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

Verify a record's position within a National Archives series hierarchy.

## Когда запускать

Scope the request to this question about a public subject. Verify a record's position within a National Archives series hierarchy.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Open exact NAID metadata and compare item/folder/series relationships.
2. Apply this acceptance test. Require matched hierarchy ID rather than relying on folder title.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require matched hierarchy ID rather than relying on folder title. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read series creator and disposition scope metadata.

## Проверка совпадений

Require matched hierarchy ID rather than relying on folder title.

## Ошибки и ограничения

A container record is not an item-level scan.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public NARA Catalog record by National Archives Identifier (NAID) and its parent identifier"}
```

```json
{"evidence": [], "limitations": ["A container record is not an item-level scan."]}
```
