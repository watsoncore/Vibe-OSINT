---
name: lei-name-history-reconciliation
description: Compare reported previous legal names with dated registry filings.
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

Compare reported previous legal names with dated registry filings.

## Когда запускать

Scope the request to this question about a public subject. Compare reported previous legal names with dated registry filings.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Review GLEIF otherNames, legal name and legal entity events, then match the local registration identifier.
2. Apply this acceptance test. Require the same LEI or registration ID. Keep transliterations apart from prior legal names.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require the same LEI or registration ID. Keep transliterations apart from prior legal names. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open a jurisdictional change-of-name filing when available.

## Проверка совпадений

Require the same LEI or registration ID. Keep transliterations apart from prior legal names.

## Ошибки и ограничения

Former and alternative names can coexist at the same time.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["Former and alternative names can coexist at the same time."]}
```
