---
name: archive-capture-redirect-proof
description: Trace which URL an archival replay actually captured.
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

Trace which URL an archival replay actually captured.

## Когда запускать

Scope the request to this question about a public subject. Trace which URL an archival replay actually captured.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open the timestamped capture and write down original URL, capture time, redirect target and final archived content.
2. Apply this acceptance test. Check HTTP and HTTPS and www variants independently. A replay redirect can jump to a different capture date.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check HTTP and HTTPS and www variants independently. A replay redirect can jump to a different capture date. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up captures for the final URL and exactly the relevant date range.

## Проверка совпадений

Check HTTP and HTTPS and www variants independently. A replay redirect can jump to a different capture date.

## Ошибки и ограничения

Timestamped URLs can replay the nearest available capture rather than the requested instant.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Timestamped URLs can replay the nearest available capture rather than the requested instant."]}
```
