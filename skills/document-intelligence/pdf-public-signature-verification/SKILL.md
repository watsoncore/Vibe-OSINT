---
name: pdf-public-signature-verification
description: Check whether a PDF shows a valid public institutional digital signature.
version: 1.0.0
category: document-intelligence
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - exiftool
  - poppler
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check whether a PDF shows a valid public institutional digital signature.

## Когда запускать

Scope the request to this question about a public subject. Check whether a PDF shows a valid public institutional digital signature.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Open the signature panel of a local PDF viewer and record signature scope, signing time and trust outcome.
2. Apply this acceptance test. Distinguish a cryptographic signature from a scanned autograph. Check signature trust independently.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish a cryptographic signature from a scanned autograph. Check signature trust independently. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find authoritative publisher hash or signing certificate documentation.

## Проверка совпадений

Distinguish a cryptographic signature from a scanned autograph. Check signature trust independently.

## Ошибки и ограничения

A valid signature does not establish that later annotations were signed.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["A valid signature does not establish that later annotations were signed."]}
```
