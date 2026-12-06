---
name: repo-archive-date-context
description: Establish the current archive status and time bounds for available activity.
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

Establish the current archive status and time bounds for available activity.

## Когда запускать

Scope the request to this question about a public subject. Establish the current archive status and time bounds for available activity.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read archived, pushed_at and updated_at from GET /repos/{owner}/{repo}, then check the upstream announcement if available.
2. Apply this acceptance test. Only archived is direct evidence of read-only status. Do not equate push or metadata time with archive time.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Only archived is direct evidence of read-only status. Do not equate push or metadata time with archive time. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find a dated original announcement or a reliable archived copy.

## Проверка совпадений

Only archived is direct evidence of read-only status. Do not equate push or metadata time with archive time.

## Ошибки и ограничения

The public REST record has no exact archive event date.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "WebBreacher/WhatsMyName"}
```

```json
{"evidence": [], "limitations": ["The public REST record has no exact archive event date."]}
```
