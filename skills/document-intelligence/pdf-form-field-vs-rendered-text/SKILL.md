---
name: pdf-form-field-vs-rendered-text
description: Determine whether a displayed field is part of a static record or a fillable
  form.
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

Determine whether a displayed field is part of a static record or a fillable form.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a displayed field is part of a static record or a fillable form.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Inspect form fields and visible labels in a locally authorized copy. Do not edit or submit the form.
2. Apply this acceptance test. Label displayed and extracted field values separately and preserve exact document version.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Label displayed and extracted field values separately and preserve exact document version. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check official filing version for its rendered static copy.

## Проверка совпадений

Label displayed and extracted field values separately and preserve exact document version.

## Ошибки и ограничения

A blank form is not an executed record.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["A blank form is not an executed record."]}
```
