---
name: lei-parent-record-check
description: Verify the direct or ultimate accounting parent published for an LEI.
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

Verify the direct or ultimate accounting parent published for an LEI.

## Когда запускать

Scope the request to this question about a public subject. Verify the direct or ultimate accounting parent published for an LEI.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. From its GLEIF record follow the direct-parent and ultimate-parent relationship links and record their exact type.
2. Apply this acceptance test. Check relationship status, accounting basis and any exception reason; keep direct and ultimate entities distinct.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check relationship status, accounting basis and any exception reason; keep direct and ultimate entities distinct. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open each parent LEI and compare the parent legal name and registration status.

## Проверка совпадений

Check relationship status, accounting basis and any exception reason; keep direct and ultimate entities distinct.

## Ошибки и ограничения

A missing parent relationship can be a declared reporting exception.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["A missing parent relationship can be a declared reporting exception."]}
```
