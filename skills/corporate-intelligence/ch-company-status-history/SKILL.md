---
name: ch-company-status-history
description: Determine whether a company is active, dissolved or under formal procedure.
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

Determine whether a company is active, dissolved or under formal procedure.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a company is active, dissolved or under formal procedure.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Use Companies House profile and filing history for the authenticated public record, record company_status and relevant dated notices.
2. Apply this acceptance test. Keep status current at observation date and distinguish proposed strike-off from completed dissolution.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep status current at observation date and distinguish proposed strike-off from completed dissolution. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use The Gazette notices for effective information.

## Проверка совпадений

Keep status current at observation date and distinguish proposed strike-off from completed dissolution.

## Ошибки и ограничения

Status alone may not supply the exact reason for dissolution.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "00000006"}
```

```json
{"evidence": [], "limitations": ["Status alone may not supply the exact reason for dissolution."]}
```
