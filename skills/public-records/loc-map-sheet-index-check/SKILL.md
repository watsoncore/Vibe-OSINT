---
name: loc-map-sheet-index-check
description: Locate the correct map sheet in a public map series.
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

Locate the correct map sheet in a public map series.

## Когда запускать

Scope the request to this question about a public subject. Locate the correct map sheet in a public map series.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Read series metadata and index sheet names, confirm sheet number and scale on the actual scan.
2. Apply this acceptance test. Match edition and revision date separately from catalog accession date.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match edition and revision date separately from catalog accession date. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare official geospatial extent if converted to coordinates.

## Проверка совпадений

Match edition and revision date separately from catalog accession date.

## Ошибки и ограничения

Map sheets can be updated while retaining the same title.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["Map sheets can be updated while retaining the same title."]}
```
