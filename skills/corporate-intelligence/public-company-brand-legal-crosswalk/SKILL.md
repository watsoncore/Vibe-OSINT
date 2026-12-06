---
name: public-company-brand-legal-crosswalk
description: Tie a product brand to an exact legal entity from a public document.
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

Tie a product brand to an exact legal entity from a public document.

## Когда запускать

Scope the request to this question about a public subject. Tie a product brand to an exact legal entity from a public document.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Compare the official website operator notice, primary corporate registry ID and public regulatory filing for the same brand.
2. Apply this acceptance test. Match jurisdiction and date, and distinguish copyright, issuer and selling entity roles.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match jurisdiction and date, and distinguish copyright, issuer and selling entity roles. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review historical terms or merger filings for times when the brand changed hands.

## Проверка совпадений

Match jurisdiction and date, and distinguish copyright, issuer and selling entity roles.

## Ошибки и ограничения

A domain copyright footer can refer to a parent instead of the contracting entity.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["A domain copyright footer can refer to a parent instead of the contracting entity."]}
```
