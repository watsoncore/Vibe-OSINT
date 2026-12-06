---
name: sec-foreign-issuer-reporting
description: Identify whether an issuer publishes domestic or foreign reporting forms.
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

Identify whether an issuer publishes domestic or foreign reporting forms.

## Когда запускать

Scope the request to this question about a public subject. Identify whether an issuer publishes domestic or foreign reporting forms.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read recent submissions forms and issuer jurisdiction, and identify 20-F/40-F and 6-K versus domestic annual/current forms.
2. Apply this acceptance test. Compare the actual form and publication calendar for the issuer rather than expecting a 10-K everywhere.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare the actual form and publication calendar for the issuer rather than expecting a 10-K everywhere. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the annual report filing cover page for filer status.

## Проверка совпадений

Compare the actual form and publication calendar for the issuer rather than expecting a 10-K everywhere.

## Ошибки и ограничения

Status can change over time after a reorganization.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["Status can change over time after a reorganization."]}
```
