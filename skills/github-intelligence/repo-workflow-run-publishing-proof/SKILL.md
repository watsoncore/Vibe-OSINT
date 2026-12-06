---
name: repo-workflow-run-publishing-proof
description: Check whether a public release workflow actually completed at a cited
  revision.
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

Check whether a public release workflow actually completed at a cited revision.

## Когда запускать

Scope the request to this question about a public subject. Check whether a public release workflow actually completed at a cited revision.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/actions/runs and filter by head_sha or workflow ID.
2. Apply this acceptance test. Require matching head_sha, status and conclusion. Record the original run permalink.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require matching head_sha, status and conclusion. Record the original run permalink. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the artifact name in the run with the actual Release asset list.

## Проверка совпадений

Require matching head_sha, status and conclusion. Record the original run permalink.

## Ошибки и ограничения

Deleted or expired workflow artifacts can prevent independent artifact recovery.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "cli/cli"}
```

```json
{"evidence": [], "limitations": ["Deleted or expired workflow artifacts can prevent independent artifact recovery."]}
```
