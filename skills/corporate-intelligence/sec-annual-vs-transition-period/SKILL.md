---
name: sec-annual-vs-transition-period
description: Detect that a filed annual-looking report covers a shortened transition
  period.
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

Detect that a filed annual-looking report covers a shortened transition period.

## Когда запускать

Scope the request to this question about a public subject. Detect that a filed annual-looking report covers a shortened transition period.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read the filing header and the fiscal year information on the SEC accession landing page.
2. Apply this acceptance test. Compare reportDate and XBRL contexts with fiscal period length to avoid a twelve-month assumption.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare reportDate and XBRL contexts with fiscal period length to avoid a twelve-month assumption. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read footnote descriptions explaining a fiscal year end change.

## Проверка совпадений

Compare reportDate and XBRL contexts with fiscal period length to avoid a twelve-month assumption.

## Ошибки и ограничения

Form label alone does not establish a uniform annual window.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["Form label alone does not establish a uniform annual window."]}
```
