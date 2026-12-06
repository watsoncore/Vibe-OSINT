---
name: repo-issue-cross-reference
description: Connect a public issue to a cited PR or follow-up issue.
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

Connect a public issue to a cited PR or follow-up issue.

## Когда запускать

Scope the request to this question about a public subject. Connect a public issue to a cited PR or follow-up issue.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/issues/{number}/timeline and inspect link or cross-reference events.
2. Apply this acceptance test. Require the originating repository and issue number. Treat verbal references without a link as candidates.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require the originating repository and issue number. Treat verbal references without a link as candidates. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the referenced issue or PR and compare its date and scope.

## Проверка совпадений

Require the originating repository and issue number. Treat verbal references without a link as candidates.

## Ошибки и ограничения

Issue timeline events may be missing for inaccessible records.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["Issue timeline events may be missing for inaccessible records."]}
```
