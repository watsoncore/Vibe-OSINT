---
name: sec-cik-identity
description: Resolve a public issuer to the SEC CIK actually attached to a filing.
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

Resolve a public issuer to the SEC CIK actually attached to a filing.

## Когда запускать

Scope the request to this question about a public subject. Resolve a public issuer to the SEC CIK actually attached to a filing.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Use company_tickers.json from SEC and fetch https://data.sec.gov/submissions/CIK0000320193.json with an identifying User-Agent.
2. Apply this acceptance test. Check ticker, exchange, issuer name and CIK at the filing date; ticker can be reused.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check ticker, exchange, issuer name and CIK at the filing date; ticker can be reused. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the filer CIK in the archived accession submission.

## Проверка совпадений

Check ticker, exchange, issuer name and CIK at the filing date; ticker can be reused.

## Ошибки и ограничения

CIK is a filer identifier and not automatically an exchange listing ID.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["CIK is a filer identifier and not automatically an exchange listing ID."]}
```
