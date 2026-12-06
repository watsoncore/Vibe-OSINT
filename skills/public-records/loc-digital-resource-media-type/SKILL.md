---
name: loc-digital-resource-media-type
description: Validate the file type and scope of a public resource linked from catalog
  metadata.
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

Validate the file type and scope of a public resource linked from catalog metadata.

## Когда запускать

Scope the request to this question about a public subject. Validate the file type and scope of a public resource linked from catalog metadata.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Open resources and files entries for the exact item and compare MIME, extension and visible viewer content.
2. Apply this acceptance test. Check derivative dimensions and source date before treating link as master asset.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check derivative dimensions and source date before treating link as master asset. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the institution's documented resource manifest.

## Проверка совпадений

Check derivative dimensions and source date before treating link as master asset.

## Ошибки и ограничения

A resource can include multiple files for one item.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["A resource can include multiple files for one item."]}
```
