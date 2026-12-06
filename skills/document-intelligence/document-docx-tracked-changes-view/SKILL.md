---
name: document-docx-tracked-changes-view
description: Decide which text is part of the released public final view.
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

Decide which text is part of the released public final view.

## Когда запускать

Scope the request to this question about a public subject. Decide which text is part of the released public final view.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Open authorized public Office document in final display mode and compare the official published version.
2. Apply this acceptance test. Quote final visible text; identify revision markings only when explicitly public and needed.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Quote final visible text; identify revision markings only when explicitly public and needed. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the publisher's previous public version for authorized redlines.

## Проверка совпадений

Quote final visible text; identify revision markings only when explicitly public and needed.

## Ошибки и ограничения

A file viewer can display rehearsal markup differently.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An author-provided public DOCX with permission to inspect the published document package"}
```

```json
{"evidence": [], "limitations": ["A file viewer can display rehearsal markup differently."]}
```
