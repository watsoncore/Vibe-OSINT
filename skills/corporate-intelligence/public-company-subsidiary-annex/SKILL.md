---
name: public-company-subsidiary-annex
description: Verify whether a legal entity appears in a dated subsidiaries appendix.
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

Verify whether a legal entity appears in a dated subsidiaries appendix.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a legal entity appears in a dated subsidiaries appendix.

## Входные данные

`subject` is a legal name plus jurisdiction, company number, CIK, accession or LEI appropriate for the selected registry. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gleif`, `edgar`, `companies-house`.

- [Primary documentation 1](https://www.gleif.org/en/lei-data/gleif-api)
- [Primary documentation 2](https://developer.company-information.service.gov.uk/)
- [Primary documentation 3](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Primary documentation 4](https://www.sec.gov/edgar/search/)

## Порядок исследования

1. Open a filed Exhibit 21 or local filings appendix and match exact name, jurisdiction and parent reporting date.
2. Apply this acceptance test. Require a matching jurisdiction or legal ID if names are similar.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require a matching jurisdiction or legal ID if names are similar. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the subsidiary's jurisdictional register for its status.

## Проверка совпадений

Require a matching jurisdiction or legal ID if names are similar.

## Ошибки и ограничения

SEC lists can omit individually insignificant subsidiaries.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "H7FNTJ4851HG0EXQ1Z70"}
```

```json
{"evidence": [], "limitations": ["SEC lists can omit individually insignificant subsidiaries."]}
```
