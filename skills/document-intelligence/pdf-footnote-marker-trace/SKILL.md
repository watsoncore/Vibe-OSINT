---
name: pdf-footnote-marker-trace
description: Verify the source footnote for a quoted table cell.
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

Verify the source footnote for a quoted table cell.

## Когда запускать

Scope the request to this question about a public subject. Verify the source footnote for a quoted table cell.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Open the exact row and column in the released PDF. Follow the cell's superscript to the footnote with scope and units.
2. Apply this acceptance test. Match marker and table number before interpreting the qualifier.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match marker and table number before interpreting the qualifier. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the referenced dataset or earlier annex for the exact measure.

## Проверка совпадений

Match marker and table number before interpreting the qualifier.

## Ошибки и ограничения

Repeated markers may be local to each table.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["Repeated markers may be local to each table."]}
```
