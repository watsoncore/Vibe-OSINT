---
name: iiif-canvas-fragment-proof
description: Cite a specific image region of an official IIIF canvas.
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

Cite a specific image region of an official IIIF canvas.

## Когда запускать

Scope the request to this question about a public subject. Cite a specific image region of an official IIIF canvas.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Find the canvas ID and image dimensions, then validate any xywh fragment against bounds.
2. Apply this acceptance test. Keep original coordinate frame and pixel scale; apply rotation only as documented.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep original coordinate frame and pixel scale; apply rotation only as documented. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the rendered full canvas if location is ambiguous.

## Проверка совпадений

Keep original coordinate frame and pixel scale; apply rotation only as documented.

## Ошибки и ограничения

A region crop omits context outside its bounds.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public IIIF Presentation manifest URL and the target canvas ID copied from it"}
```

```json
{"evidence": [], "limitations": ["A region crop omits context outside its bounds."]}
```
