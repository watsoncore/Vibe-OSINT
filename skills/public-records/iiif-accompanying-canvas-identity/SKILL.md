---
name: iiif-accompanying-canvas-identity
description: Distinguish an accompanying cover or annotation resource from the evidentiary
  page.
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

Distinguish an accompanying cover or annotation resource from the evidentiary page.

## Когда запускать

Scope the request to this question about a public subject. Distinguish an accompanying cover or annotation resource from the evidentiary page.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Review manifest starting canvas, accompanyingCanvas and item order fields.
2. Apply this acceptance test. Cross-check visual page labels before making a citation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Cross-check visual page labels before making a citation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use actual canvas ID rather than viewer URL position.

## Проверка совпадений

Cross-check visual page labels before making a citation.

## Ошибки и ограничения

An initial representative image may not appear in the document sequence.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public IIIF Presentation manifest URL and the target canvas ID copied from it"}
```

```json
{"evidence": [], "limitations": ["An initial representative image may not appear in the document sequence."]}
```
