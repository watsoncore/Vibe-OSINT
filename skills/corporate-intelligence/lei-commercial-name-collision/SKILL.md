---
name: lei-commercial-name-collision
description: Disambiguate organizations with the same commercial name using LEI.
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

Disambiguate organizations with the same commercial name using LEI.

## Когда запускать

Scope the request to this question about a public subject. Disambiguate organizations with the same commercial name using LEI.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Search GLEIF by name and filter candidates with jurisdiction and registration crosswalk fields.
2. Apply this acceptance test. Require exact jurisdiction and identifier for confirmed match; list competing candidates when unresolved.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require exact jurisdiction and identifier for confirmed match; list competing candidates when unresolved. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the legal identifier in a filing from the target organization's own investor site.

## Проверка совпадений

Require exact jurisdiction and identifier for confirmed match; list competing candidates when unresolved.

## Ошибки и ограничения

Brands can cover multiple separate legal entities.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["Brands can cover multiple separate legal entities."]}
```
