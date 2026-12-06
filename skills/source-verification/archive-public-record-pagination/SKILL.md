---
name: archive-public-record-pagination
description: Validate a page quotation in a scanned public record.
version: 1.0.0
category: source-verification
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - internet-archive
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Validate a page quotation in a scanned public record.

## Когда запускать

Scope the request to this question about a public subject. Validate a page quotation in a scanned public record.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open the archived item's sequence and compare printed page number, viewer page index and actual passage.
2. Apply this acceptance test. Record both indices and accession in a citation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record both indices and accession in a citation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check a text transcription with the visible scan if present.

## Проверка совпадений

Record both indices and accession in a citation.

## Ошибки и ограничения

Cover sheets and blank inserts alter viewer numbering.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Cover sheets and blank inserts alter viewer numbering."]}
```
