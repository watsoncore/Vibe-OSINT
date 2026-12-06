---
name: archive-asset-capture-date
description: Check whether an archived image is contemporaneous with its containing
  page.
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

Check whether an archived image is contemporaneous with its containing page.

## Когда запускать

Scope the request to this question about a public subject. Check whether an archived image is contemporaneous with its containing page.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Read archived image URL, original filename and the image's own capture timestamp from the replay.
2. Apply this acceptance test. Treat the image and HTML timestamp as separate evidence. A later image replay can alter historic page appearance.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat the image and HTML timestamp as separate evidence. A later image replay can alter historic page appearance. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare a second close capture or another public preservation archive.

## Проверка совпадений

Treat the image and HTML timestamp as separate evidence. A later image replay can alter historic page appearance.

## Ошибки и ограничения

Archival replay can fill missing assets with nearby captures.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Archival replay can fill missing assets with nearby captures."]}
```
