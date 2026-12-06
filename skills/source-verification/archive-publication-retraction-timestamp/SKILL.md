---
name: archive-publication-retraction-timestamp
description: Establish the earliest reliable public timestamp for an announced withdrawal
  of a page.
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

Establish the earliest reliable public timestamp for an announced withdrawal of a page.

## Когда запускать

Scope the request to this question about a public subject. Establish the earliest reliable public timestamp for an announced withdrawal of a page.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Compare official notice, capture of prior page and first confirmed withdrawal or redirection.
2. Apply this acceptance test. Record source chronology and distinguish replacement text from formal editorial action.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record source chronology and distinguish replacement text from formal editorial action. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the publisher's disclosure page if a decision about retraction matters.

## Проверка совпадений

Record source chronology and distinguish replacement text from formal editorial action.

## Ошибки и ограничения

Archival coverage cannot establish the exact minute of a change.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Archival coverage cannot establish the exact minute of a change."]}
```
