---
name: archive-web-difference-dedup
description: Identify text changes across two dated versions without treating template
  changes as substantive.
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

Identify text changes across two dated versions without treating template changes as substantive.

## Когда запускать

Scope the request to this question about a public subject. Identify text changes across two dated versions without treating template changes as substantive.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Extract the main visible content from comparable archived revisions and diff the paragraph order after documenting extraction.
2. Apply this acceptance test. Keep removed, added and unchanged factual paragraphs separately. Ignore dynamic menus only after reading them.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep removed, added and unchanged factual paragraphs separately. Ignore dynamic menus only after reading them. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the publisher's revision history for reasons behind substantive changes.

## Проверка совпадений

Keep removed, added and unchanged factual paragraphs separately. Ignore dynamic menus only after reading them.

## Ошибки и ограничения

Boilerplate revisions can alter checksums without editorial changes.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Boilerplate revisions can alter checksums without editorial changes."]}
```
