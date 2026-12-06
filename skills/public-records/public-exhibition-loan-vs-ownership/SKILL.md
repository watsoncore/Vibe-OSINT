---
name: public-exhibition-loan-vs-ownership
description: Distinguish venue exhibition of an artwork from ownership by that institution.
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

Distinguish venue exhibition of an artwork from ownership by that institution.

## Когда запускать

Scope the request to this question about a public subject. Distinguish venue exhibition of an artwork from ownership by that institution.

## Входные данные

`subject` is a public collection accession, library item or public archival scan. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `loc-api`, `nara-catalog`, `iiif`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.loc.gov/collections/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://iiif.io/api/presentation/3.0/)

## Порядок исследования

1. Compare object holding institution with exhibitor and documented loan credit.
2. Apply this acceptance test. Record exact exhibition dates and named lender if formally stated.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record exact exhibition dates and named lender if formally stated. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check original public loan list or catalogue tombstone.

## Проверка совпадений

Record exact exhibition dates and named lender if formally stated.

## Ошибки и ограничения

An exhibit page alone may omit lender and owner distinctions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "The exhibition page and the museum collection record for the displayed object"}
```

```json
{"evidence": [], "limitations": ["An exhibit page alone may omit lender and owner distinctions."]}
```
