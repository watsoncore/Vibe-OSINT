---
name: public-museum-accession-verification
description: Link a displayed museum object to its exact public accession number.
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

Link a displayed museum object to its exact public accession number.

## Когда запускать

Scope the request to this question about a public subject. Link a displayed museum object to its exact public accession number.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Open the institution's official collection record and match accession, title and object class.
2. Apply this acceptance test. Verify catalog ID versus donor or lot ID, and compare the documented image.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify catalog ID versus donor or lot ID, and compare the documented image. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check acquisition history for changes in naming or attribution.

## Проверка совпадений

Verify catalog ID versus donor or lot ID, and compare the documented image.

## Ошибки и ограничения

A collection can renumber objects or keep related items grouped.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A museum's public collection entry and its accession number"}
```

```json
{"evidence": [], "limitations": ["A collection can renumber objects or keep related items grouped."]}
```
