---
name: loc-library-format-crosswalk
description: Connect a public work with its scan, audio or transcript without merging
  formats.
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

Connect a public work with its scan, audio or transcript without merging formats.

## Когда запускать

Scope the request to this question about a public subject. Connect a public work with its scan, audio or transcript without merging formats.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Read original_format and digital resource identifiers within the item record.
2. Apply this acceptance test. Require accession and creator correspondence; annotate resource kind separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require accession and creator correspondence; annotate resource kind separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow transcript timecodes or page labels for precise citations.

## Проверка совпадений

Require accession and creator correspondence; annotate resource kind separately.

## Ошибки и ограничения

Alternate media may omit sections of the original.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Library of Congress item with public catalog ID"}
```

```json
{"evidence": [], "limitations": ["Alternate media may omit sections of the original."]}
```
