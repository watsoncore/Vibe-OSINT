---
name: repo-milestone-status-audit
description: Separate a project's planned work from actual milestone completion.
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

Separate a project's planned work from actual milestone completion.

## Когда запускать

Scope the request to this question about a public subject. Separate a project's planned work from actual milestone completion.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/milestones?state=all and inspect due_on, closed_at, open_issues and closed_issues.
2. Apply this acceptance test. Record whether the milestone was closed, whether it had a due date and how many issues remained.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record whether the milestone was closed, whether it had a due date and how many issues remained. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the actual release and compare the milestone's scope with shipped items.

## Проверка совпадений

Record whether the milestone was closed, whether it had a due date and how many issues remained.

## Ошибки и ограничения

Due dates can be null or changed without a release.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["Due dates can be null or changed without a release."]}
```
