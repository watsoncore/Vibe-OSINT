---
name: document-csv-leading-zero-protection
description: Preserve identifiers that look numeric in a published table.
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

Preserve identifiers that look numeric in a published table.

## Когда запускать

Scope the request to this question about a public subject. Preserve identifiers that look numeric in a published table.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Load relevant columns as strings and compare source raw cells with displayed spreadsheet values.
2. Apply this acceptance test. Require exact identifier length and leading zero pattern, separately from numeric data columns.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require exact identifier length and leading zero pattern, separately from numeric data columns. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Crosswalk the record to the matching official namespace.

## Проверка совпадений

Require exact identifier length and leading zero pattern, separately from numeric data columns.

## Ошибки и ограничения

Automatic type conversion can silently alter identifiers.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public CSV and its field dictionary, with one column containing zero-padded codes"}
```

```json
{"evidence": [], "limitations": ["Automatic type conversion can silently alter identifiers."]}
```
