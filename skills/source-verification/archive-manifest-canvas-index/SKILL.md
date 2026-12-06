---
name: archive-manifest-canvas-index
description: Find the exact IIIF canvas corresponding to a scanned page.
version: 1.0.0
category: source-verification
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - internet-archive
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Find the exact IIIF canvas corresponding to a scanned page.

## Когда запускать

Scope the request to this question about a public subject. Find the exact IIIF canvas corresponding to a scanned page.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open the primary item manifest, follow Canvas.id or sequence and match page label and embedded annotation body.
2. Apply this acceptance test. Bind image-service ID and canvas ID to the official item accession.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Bind image-service ID and canvas ID to the official item accession. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review alternate renderings only after verifying they refer to the same canvas.

## Проверка совпадений

Bind image-service ID and canvas ID to the official item accession.

## Ошибки и ограничения

Manifest v2 and v3 use different structures, and order can change.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public digitised Library of Congress item with two labelled pages and a IIIF manifest"}
```

```json
{"evidence": [], "limitations": ["Manifest v2 and v3 use different structures, and order can change."]}
```
