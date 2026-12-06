---
name: sec-filing-accession-canonicalization
description: Construct the durable SEC filing URL from a CIK and accession.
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

Construct the durable SEC filing URL from a CIK and accession.

## Когда запускать

Scope the request to this question about a public subject. Construct the durable SEC filing URL from a CIK and accession.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Remove dashes from the accession directory component, preserve the displayed accession and use unpadded CIK in the archive path.
2. Apply this acceptance test. Compare the primary document name and accession on the public landing index.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare the primary document name and accession on the public landing index. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use the exact accession in an evidence report rather than the search results URL.

## Проверка совпадений

Compare the primary document name and accession on the public landing index.

## Ошибки и ограничения

The leading zeros in data API CIK paths differ from archive directory syntax.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["The leading zeros in data API CIK paths differ from archive directory syntax."]}
```
