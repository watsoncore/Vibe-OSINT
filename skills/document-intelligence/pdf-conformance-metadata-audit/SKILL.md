---
name: pdf-conformance-metadata-audit
description: Verify a claimed PDF/A or PDF/UA profile without trusting a metadata
  flag alone.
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

Verify a claimed PDF/A or PDF/UA profile without trusting a metadata flag alone.

## Когда запускать

Scope the request to this question about a public subject. Verify a claimed PDF/A or PDF/UA profile without trusting a metadata flag alone.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Read XMP conformance identifiers and run an available offline validator such as veraPDF with the declared profile.
2. Apply this acceptance test. Record validation result and profile ID separately from a label printed on the cover.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record validation result and profile ID separately from a label printed on the cover. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check embedded font or tagged structure requirements if violations matter.

## Проверка совпадений

Record validation result and profile ID separately from a label printed on the cover.

## Ошибки и ограничения

A self-declared profile can fail validation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["A self-declared profile can fail validation."]}
```
