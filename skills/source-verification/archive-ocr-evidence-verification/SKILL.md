---
name: archive-ocr-evidence-verification
description: Verify whether an apparent historical name is OCR output or appears in
  the source image.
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

Verify whether an apparent historical name is OCR output or appears in the source image.

## Когда запускать

Scope the request to this question about a public subject. Verify whether an apparent historical name is OCR output or appears in the source image.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open the exact scan, compare OCR text line to the visible typeset text, and capture page/column context.
2. Apply this acceptance test. Quote the visible source where legible. Mark uncertain letters explicitly.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Quote the visible source where legible. Mark uncertain letters explicitly. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Search alternate spellings only after recording uncertainty.

## Проверка совпадений

Quote the visible source where legible. Mark uncertain letters explicitly.

## Ошибки и ограничения

OCR confidence is not a guarantee of correct reading.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public digitised Library of Congress item with two labelled pages and a IIIF manifest"}
```

```json
{"evidence": [], "limitations": ["OCR confidence is not a guarantee of correct reading."]}
```
