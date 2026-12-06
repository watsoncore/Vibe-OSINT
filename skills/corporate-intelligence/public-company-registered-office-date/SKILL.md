---
name: public-company-registered-office-date
description: Date a public registered office observation to its registry publication.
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

Date a public registered office observation to its registry publication.

## Когда запускать

Scope the request to this question about a public subject. Date a public registered office observation to its registry publication.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Find an address-changing company filing and line up its event date with current registered-office data.
2. Apply this acceptance test. Match jurisdiction and company number. Separate registered office from business premises or individual residences.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match jurisdiction and company number. Separate registered office from business premises or individual residences. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare annual filing cover addresses at the relevant time.

## Проверка совпадений

Match jurisdiction and company number. Separate registered office from business premises or individual residences.

## Ошибки и ограничения

Official registry address may be an agent's office or mail service.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["Official registry address may be an agent's office or mail service."]}
```
