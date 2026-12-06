---
name: document-public-manifest-citation
description: Verify a bundle manifest against files available from the agency site.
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

Verify a bundle manifest against files available from the agency site.

## Когда запускать

Scope the request to this question about a public subject. Verify a bundle manifest against files available from the agency site.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Locate manifest metadata and compare named item checksum or publisher file length where exposed.
2. Apply this acceptance test. Check algorithm, manifest date and scope of each record before diagnosing differences.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check algorithm, manifest date and scope of each record before diagnosing differences. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read individual asset revision notes or prior manifests.

## Проверка совпадений

Check algorithm, manifest date and scope of each record before diagnosing differences.

## Ошибки и ограничения

A manifest can cover only a subset of files in a distribution.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official public PDF with its source URL"}
```

```json
{"evidence": [], "limitations": ["A manifest can cover only a subset of files in a distribution."]}
```
