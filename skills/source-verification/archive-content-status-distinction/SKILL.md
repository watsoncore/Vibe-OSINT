---
name: archive-content-status-distinction
description: Distinguish a captured server error from removal of the subject page.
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

Distinguish a captured server error from removal of the subject page.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a captured server error from removal of the subject page.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Inspect replay's original status code and content where available, then compare adjacent captures.
2. Apply this acceptance test. Record the capture-specific status and avoid inferring when content was first removed.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record the capture-specific status and avoid inferring when content was first removed. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check a publisher redirect notice, replacement permalink or archived REST metadata.

## Проверка совпадений

Record the capture-specific status and avoid inferring when content was first removed.

## Ошибки и ограничения

Automated crawlers can capture temporary server errors.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Automated crawlers can capture temporary server errors."]}
```
