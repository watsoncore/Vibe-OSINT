---
name: archive-canonical-url-parameter-filter
description: Separate a source's essential URL parameters from analytics parameters
  in a citation.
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

Separate a source's essential URL parameters from analytics parameters in a citation.

## Когда запускать

Scope the request to this question about a public subject. Separate a source's essential URL parameters from analytics parameters in a citation.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Compare raw and cleaned URL only after opening both permitted public views and checking described object IDs.
2. Apply this acceptance test. Keep query terms that select an object, language, date or revision. Drop pure tracking only when content matches.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep query terms that select an object, language, date or revision. Drop pure tracking only when content matches. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open rel=canonical or archive record for the stable URL.

## Проверка совпадений

Keep query terms that select an object, language, date or revision. Drop pure tracking only when content matches.

## Ошибки и ограничения

An aggressive URL cleaner can silently select a different document.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["An aggressive URL cleaner can silently select a different document."]}
```
