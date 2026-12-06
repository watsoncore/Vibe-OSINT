---
name: public-company-merger-vs-brand-sale
description: Distinguish ownership transition of a corporation from an asset or brand
  sale.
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

Distinguish ownership transition of a corporation from an asset or brand sale.

## Когда запускать

Scope the request to this question about a public subject. Distinguish ownership transition of a corporation from an asset or brand sale.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read official transaction announcement and definitive filing, then compare the named buyer, seller and assets or equity.
2. Apply this acceptance test. Verify transaction structure and closing date instead of relying on announcement language.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify transaction structure and closing date instead of relying on announcement language. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open post-close filing or registry successor record.

## Проверка совпадений

Verify transaction structure and closing date instead of relying on announcement language.

## Ошибки и ограничения

An announced agreement can close later or fail to complete.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["An announced agreement can close later or fail to complete."]}
```
