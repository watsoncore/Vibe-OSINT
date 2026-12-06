---
name: sec-exhibit-source-chain
description: Link a quoted contract exhibit to the SEC accession that published it.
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

Link a quoted contract exhibit to the SEC accession that published it.

## Когда запускать

Scope the request to this question about a public subject. Link a quoted contract exhibit to the SEC accession that published it.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Open the filing index and match the exhibit number, document sequence and exact HTML file.
2. Apply this acceptance test. Check whether the accession incorporates by reference an earlier filing instead of attaching the exact contract.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check whether the accession incorporates by reference an earlier filing instead of attaching the exact contract. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the earlier accession if the referenced text cannot be found in the current filing.

## Проверка совпадений

Check whether the accession incorporates by reference an earlier filing instead of attaching the exact contract.

## Ошибки и ограничения

Exhibits may omit confidential schedules or signatures.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0000320193"}
```

```json
{"evidence": [], "limitations": ["Exhibits may omit confidential schedules or signatures."]}
```
