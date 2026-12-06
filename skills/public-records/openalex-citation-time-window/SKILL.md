---
name: openalex-citation-time-window
description: Explain why the same work has different citation counts across observations.
version: 1.0.0
category: public-records
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - crossref
  - openalex
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Explain why the same work has different citation counts across observations.

## Когда запускать

Scope the request to this question about a public subject. Explain why the same work has different citation counts across observations.

## Входные данные

`subject` is a publication DOI, a public scholarly index ID or a collection record. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `crossref`, `openalex`.

- [Primary documentation 1](https://www.crossref.org/documentation/retrieve-metadata/rest-api/)
- [Primary documentation 2](https://api.crossref.org/swagger-ui/index.html)
- [Primary documentation 3](https://docs.openalex.org/)
- [Primary documentation 4](https://www.loc.gov/apis/)

## Порядок исследования

1. Record OpenAlex cited_by_count and counts_by_year along with capture dates, then compare a different database using the same scope.
2. Apply this acceptance test. Treat database counts as index observations. Match DOI and time interval before computing any change.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat database counts as index observations. Match DOI and time interval before computing any change. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect a few recently indexed cited-by works for scope differences.

## Проверка совпадений

Treat database counts as index observations. Match DOI and time interval before computing any change.

## Ошибки и ограничения

Citation counts can move after backfills, deduplication and index corrections.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "OpenAlex record for DOI 10.1038/nature14539 and citations published in a selected year"}
```

```json
{"evidence": [], "limitations": ["Citation counts can move after backfills, deduplication and index corrections."]}
```
