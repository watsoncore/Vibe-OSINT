---
name: document-dataset-version-checksum
description: Tie a cited public dataset to the exact released package.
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

Tie a cited public dataset to the exact released package.

## Когда запускать

Scope the request to this question about a public subject. Tie a cited public dataset to the exact released package.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Read official version metadata, checksum or manifest. Hash the authorized local download.
2. Apply this acceptance test. Verify name, version and published hash algorithm before comparing checksums.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify name, version and published hash algorithm before comparing checksums. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the dataset DOI or release changelog for the version.

## Проверка совпадений

Verify name, version and published hash algorithm before comparing checksums.

## Ошибки и ограничения

An unversioned download URL can silently change.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public release ZIP and the SHA-256 manifest published on the same release page"}
```

```json
{"evidence": [], "limitations": ["An unversioned download URL can silently change."]}
```
