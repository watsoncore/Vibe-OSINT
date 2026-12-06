---
name: archive-frontpage-vs-deep-url
description: Determine whether an archived citation points to the exact resource or
  a generic homepage.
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

Determine whether an archived citation points to the exact resource or a generic homepage.

## Когда запускать

Scope the request to this question about a public subject. Determine whether an archived citation points to the exact resource or a generic homepage.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open the capture at the full path and compare page title and canonical URL against the user's cited material.
2. Apply this acceptance test. Reject generic login, homepage or site removal replacements as content corroboration.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Reject generic login, homepage or site removal replacements as content corroboration. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Search quoted title or a stable identifier in the original site archive.

## Проверка совпадений

Reject generic login, homepage or site removal replacements as content corroboration.

## Ошибки и ограничения

Some URLs are archived only after redirecting to a new path.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Some URLs are archived only after redirecting to a new path."]}
```
