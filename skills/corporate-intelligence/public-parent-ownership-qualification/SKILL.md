---
name: public-parent-ownership-qualification
description: Distinguish control in a public financial report from percent ownership
  of a brand.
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

Distinguish control in a public financial report from percent ownership of a brand.

## Когда запускать

Scope the request to this question about a public subject. Distinguish control in a public financial report from percent ownership of a brand.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Read the annual consolidation notes and primary corporate registry relationship for the legal entity.
2. Apply this acceptance test. Record the relationship definition, reporting basis and date before labeling a graph edge.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record the relationship definition, reporting basis and date before labeling a graph edge. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the next annual report for changes or disposal.

## Проверка совпадений

Record the relationship definition, reporting basis and date before labeling a graph edge.

## Ошибки и ограничения

A consolidation rule can include control without majority ownership.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["A consolidation rule can include control without majority ownership."]}
```
