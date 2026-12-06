---
name: ch-overseas-establishment-link
description: Identify the foreign company associated with a UK establishment record.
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

Identify the foreign company associated with a UK establishment record.

## Когда запускать

Scope the request to this question about a public subject. Identify the foreign company associated with a UK establishment record.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read exact company number prefix and the profile's linked overseas company or branch references.
2. Apply this acceptance test. Confirm both IDs and jurisdiction because the branch is not automatically an independent UK entity.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Confirm both IDs and jurisdiction because the branch is not automatically an independent UK entity. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the foreign registry using the reported company ID.

## Проверка совпадений

Confirm both IDs and jurisdiction because the branch is not automatically an independent UK entity.

## Ошибки и ограничения

Shared trading names between branch and parent can conceal separate records.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["Shared trading names between branch and parent can conceal separate records."]}
```
