---
name: sec-xbrl-unit-normalization
description: Verify units before comparing the same company fact between periods.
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

Verify units before comparing the same company fact between periods.

## Когда запускать

Scope the request to this question about a public subject. Verify units before comparing the same company fact between periods.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read SEC companyfacts for the CIK and chosen US-GAAP concept, then inspect units and date intervals.
2. Apply this acceptance test. Preserve decimals and scope of USD, shares or USD-per-share. Match reporting end and accession separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Preserve decimals and scope of USD, shares or USD-per-share. Match reporting end and accession separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the original Inline XBRL context to understand dimensions or restatement.

## Проверка совпадений

Preserve decimals and scope of USD, shares or USD-per-share. Match reporting end and accession separately.

## Ошибки и ограничения

Concept tags and units can be duplicated across periods.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["Concept tags and units can be duplicated across periods."]}
```
