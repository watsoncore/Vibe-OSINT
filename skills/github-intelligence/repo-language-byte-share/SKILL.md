---
name: repo-language-byte-share
description: Check the language proportions GitHub computed for a public repository.
version: 1.0.0
category: github-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - github-rest
  - gh
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check the language proportions GitHub computed for a public repository.

## Когда запускать

Scope the request to this question about a public subject. Check the language proportions GitHub computed for a public repository.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/languages and divide each byte count by the sum of returned counts.
2. Apply this acceptance test. Report byte fractions and keep language names exactly as returned. Check vendored assets separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Report byte fractions and keep language names exactly as returned. Check vendored assets separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect .gitattributes linguist overrides at the same commit.

## Проверка совпадений

Report byte fractions and keep language names exactly as returned. Check vendored assets separately.

## Ошибки и ограничения

Byte share does not measure effort or runtime relevance.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["Byte share does not measure effort or runtime relevance."]}
```
