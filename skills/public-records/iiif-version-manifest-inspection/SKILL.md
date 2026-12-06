---
name: iiif-version-manifest-inspection
description: Verify an IIIF collection link is a presentation manifest for the expected
  item.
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

Verify an IIIF collection link is a presentation manifest for the expected item.

## Когда запускать

Scope the request to this question about a public subject. Verify an IIIF collection link is a presentation manifest for the expected item.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Read the JSON type/context and locate item Canvases using the documented Presentation version.
2. Apply this acceptance test. Distinguish a collection, manifest and image service URL.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish a collection, manifest and image service URL. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify exact canvas media body for the cited page.

## Проверка совпадений

Distinguish a collection, manifest and image service URL.

## Ошибки и ограничения

Presentation 2 uses sequences, while version 3 uses items.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public IIIF Presentation manifest URL and the target canvas ID copied from it"}
```

```json
{"evidence": [], "limitations": ["Presentation 2 uses sequences, while version 3 uses items."]}
```
