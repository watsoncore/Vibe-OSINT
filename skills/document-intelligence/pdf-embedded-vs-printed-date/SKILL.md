---
name: pdf-embedded-vs-printed-date
description: Separate PDF creation metadata from printed publication date.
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

Separate PDF creation metadata from printed publication date.

## Когда запускать

Scope the request to this question about a public subject. Separate PDF creation metadata from printed publication date.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Use pdfinfo on the public PDF and compare CreationDate/ModDate with cover, imprint and official landing record.
2. Apply this acceptance test. Record each date's role. Verify the publisher document ID before building a chronology.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record each date's role. Verify the publisher document ID before building a chronology. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare archived copies for revised files.

## Проверка совпадений

Record each date's role. Verify the publisher document ID before building a chronology.

## Ошибки и ограничения

Metadata can be overwritten by export or scanning.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["Metadata can be overwritten by export or scanning."]}
```
