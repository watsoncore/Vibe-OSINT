---
name: pdf-multi-column-reading-order
description: Check whether extracted text mixed simultaneous columns.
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

Check whether extracted text mixed simultaneous columns.

## Когда запускать

Scope the request to this question about a public subject. Check whether extracted text mixed simultaneous columns.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Compare pdftotext default with -layout, and inspect page coordinates against visible paragraphs.
2. Apply this acceptance test. Review column headings and paragraph continuation before treating adjacent output lines as related.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Review column headings and paragraph continuation before treating adjacent output lines as related. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open official accessible version when available.

## Проверка совпадений

Review column headings and paragraph continuation before treating adjacent output lines as related.

## Ошибки и ограничения

Tagged reading order can differ from text layer drawing order.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["Tagged reading order can differ from text layer drawing order."]}
```
