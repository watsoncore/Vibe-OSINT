---
name: document-docx-core-properties
description: Interpret the dates in an authorized public Office document.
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

Interpret the dates in an authorized public Office document.

## Когда запускать

Scope the request to this question about a public subject. Interpret the dates in an authorized public Office document.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Read document core properties with a read-only ZIP/XML parser and compare against visible title page and source history.
2. Apply this acceptance test. Label core creation, modified and release dates separately. Avoid publishing personal local author fields.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Label core creation, modified and release dates separately. Avoid publishing personal local author fields. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the agency's published PDF copy and revision list.

## Проверка совпадений

Label core creation, modified and release dates separately. Avoid publishing personal local author fields.

## Ошибки и ограничения

Core properties can be inherited from a template.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An author-provided public DOCX with permission to inspect the published document package"}
```

```json
{"evidence": [], "limitations": ["Core properties can be inherited from a template."]}
```
