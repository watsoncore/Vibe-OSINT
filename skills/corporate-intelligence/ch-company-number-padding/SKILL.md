---
name: ch-company-number-padding
description: Avoid joining a UK company record against a wrong differently padded
  identifier.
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

Avoid joining a UK company record against a wrong differently padded identifier.

## Когда запускать

Scope the request to this question about a public subject. Avoid joining a UK company record against a wrong differently padded identifier.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Retain registered company number as a string including leading zeros and jurisdictional prefixes, then open the official search.
2. Apply this acceptance test. Compare company type and registration prefix with the supplied claim.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare company type and registration prefix with the supplied claim. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use the same identifier outside Companies House only after checking namespace.

## Проверка совпадений

Compare company type and registration prefix with the supplied claim.

## Ошибки и ограничения

Spreadsheet numeric conversions can drop leading zeros or corrupt identifiers.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "00000006"}
```

```json
{"evidence": [], "limitations": ["Spreadsheet numeric conversions can drop leading zeros or corrupt identifiers."]}
```
