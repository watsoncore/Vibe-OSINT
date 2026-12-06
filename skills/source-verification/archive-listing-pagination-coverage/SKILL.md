---
name: archive-listing-pagination-coverage
description: Check whether an archived index captures the page range needed to support
  a membership claim.
version: 1.0.0
category: source-verification
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - internet-archive
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check whether an archived index captures the page range needed to support a membership claim.

## Когда запускать

Scope the request to this question about a public subject. Check whether an archived index captures the page range needed to support a membership claim.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Inspect pagination, fetched content and capture dates for the target index, document every examined page.
2. Apply this acceptance test. Confirm that archived pages belong to the same snapshot series and exact cursor parameter.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Confirm that archived pages belong to the same snapshot series and exact cursor parameter. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use an item-level archive capture to corroborate presence when available.

## Проверка совпадений

Confirm that archived pages belong to the same snapshot series and exact cursor parameter.

## Ошибки и ограничения

A preserved first page cannot establish absence from later pages.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["A preserved first page cannot establish absence from later pages."]}
```
