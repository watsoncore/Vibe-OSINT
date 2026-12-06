---
name: repo-issue-template-audit
description: Determine which public issue types the project asks reporters to use.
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

Determine which public issue types the project asks reporters to use.

## Когда запускать

Scope the request to this question about a public subject. Determine which public issue types the project asks reporters to use.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/contents/.github/ISSUE_TEMPLATE and open the templates at an exact ref.
2. Apply this acceptance test. Distinguish config.yml contact routes from issue form or Markdown template files.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish config.yml contact routes from issue form or Markdown template files. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the directory tree on a release tag to the current branch.

## Проверка совпадений

Distinguish config.yml contact routes from issue form or Markdown template files.

## Ошибки и ограничения

The API can return 404 where templates are in an organization defaults repository.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["The API can return 404 where templates are in an organization defaults repository."]}
```
