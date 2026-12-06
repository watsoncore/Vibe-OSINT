---
name: archive-observation-missingness
description: Interpret an archive lookup's empty result without inferring censorship
  or deletion.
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

Interpret an archive lookup's empty result without inferring censorship or deletion.

## Когда запускать

Scope the request to this question about a public subject. Interpret an archive lookup's empty result without inferring censorship or deletion.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Try exact canonical path and known alternate official URLs, then inspect archive coverage and source restrictions.
2. Apply this acceptance test. Write that no qualifying capture appeared under the tested scope, with exact date window and tools.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Write that no qualifying capture appeared under the tested scope, with exact date window and tools. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check another public archive or the publisher's revision history.

## Проверка совпадений

Write that no qualifying capture appeared under the tested scope, with exact date window and tools.

## Ошибки и ограничения

An archive can omit material for reasons that are indistinguishable externally.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["An archive can omit material for reasons that are indistinguishable externally."]}
```
