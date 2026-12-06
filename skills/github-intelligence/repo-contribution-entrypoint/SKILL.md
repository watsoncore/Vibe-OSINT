---
name: repo-contribution-entrypoint
description: Find the exact repository version of its contribution rules.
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

Find the exact repository version of its contribution rules.

## Когда запускать

Scope the request to this question about a public subject. Find the exact repository version of its contribution rules.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/community/profile and follow files.contributing.html_url.
2. Apply this acceptance test. Check whether the link applies at project scope or is inherited from an organization defaults repository.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check whether the link applies at project scope or is inherited from an organization defaults repository. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use the contributors guide history to place a change in procedure on a date.

## Проверка совпадений

Check whether the link applies at project scope or is inherited from an organization defaults repository.

## Ошибки и ограничения

The community profile can omit custom documentation stored in other paths.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["The community profile can omit custom documentation stored in other paths."]}
```
