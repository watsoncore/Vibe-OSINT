---
name: ch-charges-discharge-check
description: Verify whether a specific UK corporate charge was marked satisfied.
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

Verify whether a specific UK corporate charge was marked satisfied.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a specific UK corporate charge was marked satisfied.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Open Companies House charges for a company number and match unique charge code or created-on date.
2. Apply this acceptance test. Distinguish outstanding, satisfied and released status. Record filing identifiers where available.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish outstanding, satisfied and released status. Record filing identifiers where available. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the satisfaction filing or register document for a date-bearing source.

## Проверка совпадений

Distinguish outstanding, satisfied and released status. Record filing identifiers where available.

## Ошибки и ограничения

A charge on a related entity can have similar lender text but a different identifier.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "00000006"}
```

```json
{"evidence": [], "limitations": ["A charge on a related entity can have similar lender text but a different identifier."]}
```
