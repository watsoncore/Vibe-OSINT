---
name: sec-company-concept-restatement
description: Check whether a fact was restated through a later accession.
version: 1.0.0
category: corporate-intelligence
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - gleif
  - edgar
  - companies-house
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check whether a fact was restated through a later accession.

## Когда запускать

Scope the request to this question about a public subject. Check whether a fact was restated through a later accession.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Compare matching XBRL concept rows with the same units, start/end and different accn or filed dates.
2. Apply this acceptance test. Keep fiscal context, earliest value, amended value and source accessions. Exclude different scopes or dimensions.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep fiscal context, earliest value, amended value and source accessions. Exclude different scopes or dimensions. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read any restatement disclosure and amended form for explanation.

## Проверка совпадений

Keep fiscal context, earliest value, amended value and source accessions. Exclude different scopes or dimensions.

## Ошибки и ограничения

Later entries can represent a separate report scope instead of a restatement.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["Later entries can represent a separate report scope instead of a restatement."]}
```
