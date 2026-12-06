---
name: repo-fork-parent-chain
description: Trace a fork to the GitHub parent and source recorded by the platform.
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

Trace a fork to the GitHub parent and source recorded by the platform.

## Когда запускать

Scope the request to this question about a public subject. Trace a fork to the GitHub parent and source recorded by the platform.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo} and project fork, parent.full_name and source.full_name.
2. Apply this acceptance test. Direct parent and ultimate source represent different hops. Match the repository IDs where available.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Direct parent and ultimate source represent different hops. Match the repository IDs where available. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Request the parent record separately to see its current visibility and archival state.

## Проверка совпадений

Direct parent and ultimate source represent different hops. Match the repository IDs where available.

## Ошибки и ограничения

A detached or transferred fork can have changed provenance since a past citation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "octocat/Spoon-Knife"}
```

```json
{"evidence": [], "limitations": ["A detached or transferred fork can have changed provenance since a past citation."]}
```
