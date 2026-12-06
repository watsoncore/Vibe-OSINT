---
name: pdf-redaction-boundary-check
description: Verify whether public content is visibly redacted before quoting it.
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

Verify whether public content is visibly redacted before quoting it.

## Когда запускать

Scope the request to this question about a public subject. Verify whether public content is visibly redacted before quoting it.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Inspect the released copy and its official redaction explanation. Quote only visible text and normal authorized public metadata.
2. Apply this acceptance test. Describe visible redaction marks without trying to recover hidden material.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Describe visible redaction marks without trying to recover hidden material. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare a later explicitly released public version if needed.

## Проверка совпадений

Describe visible redaction marks without trying to recover hidden material.

## Ошибки и ограничения

A dark mark can indicate formatting rather than a formal redaction.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["A dark mark can indicate formatting rather than a formal redaction."]}
```
