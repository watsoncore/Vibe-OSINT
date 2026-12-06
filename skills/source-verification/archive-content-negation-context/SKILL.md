---
name: archive-content-negation-context
description: Verify a quotation whose meaning depends on negation or surrounding qualifiers.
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

Verify a quotation whose meaning depends on negation or surrounding qualifiers.

## Когда запускать

Scope the request to this question about a public subject. Verify a quotation whose meaning depends on negation or surrounding qualifiers.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open the exact preserved page and read the whole sentence and adjacent paragraph, including headings and footnotes.
2. Apply this acceptance test. Record any limiting clause that changes the apparent claim and cite its location.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record any limiting clause that changes the apparent claim and cite its location. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare an original report that the page quotes.

## Проверка совпадений

Record any limiting clause that changes the apparent claim and cite its location.

## Ошибки и ограничения

Short snippets can erase negation, dates and attribution.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Short snippets can erase negation, dates and attribution."]}
```
