---
name: sec-report-amendment-order
description: Pair a filing amendment with the precise filing period it revises.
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

Pair a filing amendment with the precise filing period it revises.

## Когда запускать

Scope the request to this question about a public subject. Pair a filing amendment with the precise filing period it revises.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read submissions filings.recent and identify the same period for form 10-K and 10-K/A.
2. Apply this acceptance test. Compare reportDate, filingDate and accession. Read the amendment cover about which sections were changed.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare reportDate, filingDate and accession. Read the amendment cover about which sections were changed. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the original filing and the latest substantive amendment separately.

## Проверка совпадений

Compare reportDate, filingDate and accession. Read the amendment cover about which sections were changed.

## Ошибки и ограничения

Amendments can replace only selected content rather than the whole report.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["Amendments can replace only selected content rather than the whole report."]}
```
