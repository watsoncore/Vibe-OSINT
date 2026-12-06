---
name: repo-commit-signer-status
description: Distinguish GitHub signature verification from a claimed repository author.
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

Distinguish GitHub signature verification from a claimed repository author.

## Когда запускать

Scope the request to this question about a public subject. Distinguish GitHub signature verification from a claimed repository author.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/commits/{sha} and isolate commit.verification.
2. Apply this acceptance test. Record verified and reason at observation time. Keep the public commit SHA as the identifier.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record verified and reason at observation time. Keep the public commit SHA as the identifier. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect signed tag verification independently when establishing release provenance.

## Проверка совпадений

Record verified and reason at observation time. Keep the public commit SHA as the identifier.

## Ошибки и ограничения

A valid signature does not establish a person's real-world identity.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["A valid signature does not establish a person's real-world identity."]}
```
