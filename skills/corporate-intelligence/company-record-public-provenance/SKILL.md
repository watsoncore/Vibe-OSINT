---
name: company-record-public-provenance
description: Trace a corporate dataset row to the underlying primary registry filing.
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

Trace a corporate dataset row to the underlying primary registry filing.

## Когда запускать

Scope the request to this question about a public subject. Trace a corporate dataset row to the underlying primary registry filing.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Capture dataset's source pointer, then open the official jurisdiction-specific entity record.
2. Apply this acceptance test. Verify company number and extract the source date, with aggregator assertion kept separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify company number and extract the source date, with aggregator assertion kept separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

If conflicting data exist, decide which evidence relates to the relevant date and field.

## Проверка совпадений

Verify company number and extract the source date, with aggregator assertion kept separately.

## Ошибки и ограничения

An aggregator can mirror the same primary source as a second aggregator.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["An aggregator can mirror the same primary source as a second aggregator."]}
```
