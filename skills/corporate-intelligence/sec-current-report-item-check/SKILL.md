---
name: sec-current-report-item-check
description: Verify which item number in a public 8-K supports a reported event.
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

Verify which item number in a public 8-K supports a reported event.

## Когда запускать

Scope the request to this question about a public subject. Verify which item number in a public 8-K supports a reported event.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Find the 8-K accession in submissions and open the primary document or specific exhibit.
2. Apply this acceptance test. Quote the exact item label and event date. Distinguish item 2.02 results from other material information.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Quote the exact item label and event date. Distinguish item 2.02 results from other material information. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review subsequent 8-K amendments or attached press releases.

## Проверка совпадений

Quote the exact item label and event date. Distinguish item 2.02 results from other material information.

## Ошибки и ограничения

An accession can contain exhibits with dates earlier than filing date.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["An accession can contain exhibits with dates earlier than filing date."]}
```
