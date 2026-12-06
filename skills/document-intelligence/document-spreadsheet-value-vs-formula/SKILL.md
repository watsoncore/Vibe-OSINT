---
name: document-spreadsheet-value-vs-formula
description: Check whether a public spreadsheet number is a value or a formula result.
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

Check whether a public spreadsheet number is a value or a formula result.

## Когда запускать

Scope the request to this question about a public subject. Check whether a public spreadsheet number is a value or a formula result.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Open an authorized local copy in a viewer, inspect displayed value, formula and referenced sheet names.
2. Apply this acceptance test. Compare cached value and formula dependencies and record calculation mode if available.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare cached value and formula dependencies and record calculation mode if available. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the official flat CSV release for a value-only view.

## Проверка совпадений

Compare cached value and formula dependencies and record calculation mode if available.

## Ошибки и ограничения

Recalculation may change a snapshot if inputs or formula versions differ.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official regulator workbook with a published totals sheet and the cell address to compare"}
```

```json
{"evidence": [], "limitations": ["Recalculation may change a snapshot if inputs or formula versions differ."]}
```
