---
name: pdf-attachment-manifest-audit
description: Determine which attached files the publisher supplies with a public PDF.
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

Determine which attached files the publisher supplies with a public PDF.

## Когда запускать

Scope the request to this question about a public subject. Determine which attached files the publisher supplies with a public PDF.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. List attachments with pdfdetach -list. Record names and sizes, and open only explicitly authorized nonexecutable evidence.
2. Apply this acceptance test. Cross-check an attachment against the published annex list and exact accession.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Cross-check an attachment against the published annex list and exact accession. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the source portal's separate annex downloads.

## Проверка совпадений

Cross-check an attachment against the published annex list and exact accession.

## Ошибки и ограничения

Embedded attachments can be absent, mislabeled or versioned independently.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["Embedded attachments can be absent, mislabeled or versioned independently."]}
```
