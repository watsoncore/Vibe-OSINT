---
name: repo-pull-merge-link
description: Trace a public pull request to a merged source change.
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

Trace a public pull request to a merged source change.

## Когда запускать

Scope the request to this question about a public subject. Trace a public pull request to a merged source change.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/pulls/{number}; inspect merged_at, base.ref and merge_commit_sha.
2. Apply this acceptance test. Use merged_at together with the commit lookup because merge_commit_sha can be provisional before merge.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use merged_at together with the commit lookup because merge_commit_sha can be provisional before merge. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the merge commit and its PR association on the target branch.

## Проверка совпадений

Use merged_at together with the commit lookup because merge_commit_sha can be provisional before merge.

## Ошибки и ограничения

Squash and rebase strategies can rewrite individual commit hashes.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["Squash and rebase strategies can rewrite individual commit hashes."]}
```
