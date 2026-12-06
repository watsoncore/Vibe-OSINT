---
name: public-library-edition-disambiguation
description: Disambiguate editions of a book when a claimed quote appears only in
  one.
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

Disambiguate editions of a book when a claimed quote appears only in one.

## Когда запускать

Scope the request to this question about a public subject. Disambiguate editions of a book when a claimed quote appears only in one.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Compare ISBN, imprint, publication year and edition note in official library records.
2. Apply this acceptance test. Inspect exact page in the matching edition rather than assuming pagination repeats.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Inspect exact page in the matching edition rather than assuming pagination repeats. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check national bibliography or publisher edition history.

## Проверка совпадений

Inspect exact page in the matching edition rather than assuming pagination repeats.

## Ошибки и ограничения

Reprints can share title and author with revised content.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Two public library catalogue records with their ISBN or ISSN and publication years"}
```

```json
{"evidence": [], "limitations": ["Reprints can share title and author with revised content."]}
```
