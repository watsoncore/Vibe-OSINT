---
name: loc-location-subject-vs-producer
description: Identify why a public geographical label appears in a library catalog.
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

Identify why a public geographical label appears in a library catalog.

## Когда запускать

Scope the request to this question about a public subject. Identify why a public geographical label appears in a library catalog.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Read location, subject and creation statement and inspect the original item caption.
2. Apply this acceptance test. Distinguish depicted place, publication place and holding institution.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish depicted place, publication place and holding institution. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare a historical place gazetteer if the place label changed.

## Проверка совпадений

Distinguish depicted place, publication place and holding institution.

## Ошибки и ограничения

Single location metadata fields may aggregate distinct roles.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["Single location metadata fields may aggregate distinct roles."]}
```
