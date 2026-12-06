---
name: nara-file-unit-vs-exhibit
description: Connect cited evidence to an archival file unit and its visible exhibits.
version: 1.0.0
category: public-records
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - loc-api
  - nara-catalog
  - iiif
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Connect cited evidence to an archival file unit and its visible exhibits.

## Когда запускать

Scope the request to this question about a public subject. Connect cited evidence to an archival file unit and its visible exhibits.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Compare file unit title and displayed object metadata, then map quoted evidence to an exact page or resource.
2. Apply this acceptance test. Verify accession, sequence and revision when comparing documents with similar names.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify accession, sequence and revision when comparing documents with similar names. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check official inventory if exhibits are listed separately.

## Проверка совпадений

Verify accession, sequence and revision when comparing documents with similar names.

## Ошибки и ограничения

Physical original order may differ from digital presentation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public NARA Catalog record by National Archives Identifier (NAID) and its parent identifier"}
```

```json
{"evidence": [], "limitations": ["Physical original order may differ from digital presentation."]}
```
