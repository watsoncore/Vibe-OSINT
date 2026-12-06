---
name: repo-organization-relationship-proof
description: Distinguish a public organization-owned project from an unrelated copy.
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

Distinguish a public organization-owned project from an unrelated copy.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a public organization-owned project from an unrelated copy.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo} and GET /orgs/{owner}; match owner.type and public organization slug.
2. Apply this acceptance test. Confirm the official organization website references the same repository or namespace.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Confirm the official organization website references the same repository or namespace. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the official organization project directory for names of related repos.

## Проверка совпадений

Confirm the official organization website references the same repository or namespace.

## Ошибки и ограничения

Organization membership data may be private and is unnecessary for this check.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["Organization membership data may be private and is unnecessary for this check."]}
```
