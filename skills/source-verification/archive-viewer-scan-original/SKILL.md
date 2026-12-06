---
name: archive-viewer-scan-original
description: Find the authoritative scan behind a thumbnail or low-resolution embedded
  view.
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

Find the authoritative scan behind a thumbnail or low-resolution embedded view.

## Когда запускать

Scope the request to this question about a public subject. Find the authoritative scan behind a thumbnail or low-resolution embedded view.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Inspect a collection's rights and image/download metadata, then open the highest permitted official derivative.
2. Apply this acceptance test. Match source item ID and scan sequence. Retain the derivative size and checksum when recorded.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match source item ID and scan sequence. Retain the derivative size and checksum when recorded. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the viewer manifest if resolutions or crop sizes differ.

## Проверка совпадений

Match source item ID and scan sequence. Retain the derivative size and checksum when recorded.

## Ошибки и ограничения

Thumbnail color correction can differ from the original scan.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public digitised Library of Congress item with two labelled pages and a IIIF manifest"}
```

```json
{"evidence": [], "limitations": ["Thumbnail color correction can differ from the original scan."]}
```
