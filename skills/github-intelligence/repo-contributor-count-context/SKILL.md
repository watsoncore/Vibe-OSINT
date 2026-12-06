---
name: repo-contributor-count-context
description: Compare a repository's published contributor listing with its aggregation
  rules.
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

Compare a repository's published contributor listing with its aggregation rules.

## Когда запускать

Scope the request to this question about a public subject. Compare a repository's published contributor listing with its aggregation rules.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/contributors?anon=0 and page only the required range.
2. Apply this acceptance test. Use count and displayed public login only. Keep bots and anonymous contributions outside a person-count conclusion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use count and displayed public login only. Keep bots and anonymous contributions outside a person-count conclusion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check CONTRIBUTORS or maintainers documentation for roles rather than inferring them.

## Проверка совпадений

Use count and displayed public login only. Keep bots and anonymous contributions outside a person-count conclusion.

## Ошибки и ограничения

GitHub caches contributor data and can aggregate email aliases.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["GitHub caches contributor data and can aggregate email aliases."]}
```
