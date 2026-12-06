---
name: loc-item-id-canonical-url
description: Anchor a Library of Congress citation to the actual catalog item.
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

Anchor a Library of Congress citation to the actual catalog item.

## Когда запускать

Scope the request to this question about a public subject. Anchor a Library of Congress citation to the actual catalog item.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Open loc.gov/item/{identifier}/ and JSON metadata if offered, then verify id and item.url.
2. Apply this acceptance test. Match exact item ID and subject type across formats.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match exact item ID and subject type across formats. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use permalink as the evidence source rather than search URL.

## Проверка совпадений

Match exact item ID and subject type across formats.

## Ошибки и ограничения

A search result can represent an entire collection.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["A search result can represent an entire collection."]}
```
