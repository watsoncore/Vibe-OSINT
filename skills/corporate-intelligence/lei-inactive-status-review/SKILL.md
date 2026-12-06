---
name: lei-inactive-status-review
description: Explain whether LEI status or entity activity changed in a case.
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

Explain whether LEI status or entity activity changed in a case.

## Когда запускать

Scope the request to this question about a public subject. Explain whether LEI status or entity activity changed in a case.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Compare entity.status with registration.status and renewal metadata in the exact LEI record.
2. Apply this acceptance test. State which is LAPSED or INACTIVE and dates, without inferring dissolution solely from a lapsed LEI.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. State which is LAPSED or INACTIVE and dates, without inferring dissolution solely from a lapsed LEI. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify actual dissolution in the official corporate registry.

## Проверка совпадений

State which is LAPSED or INACTIVE and dates, without inferring dissolution solely from a lapsed LEI.

## Ошибки и ограничения

A late renewal can occur while the entity continues trading.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["A late renewal can occur while the entity continues trading."]}
```
