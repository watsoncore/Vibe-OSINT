---
name: repo-issue-label-glossary
description: Establish what an issue label means in the repository that uses it.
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

Establish what an issue label means in the repository that uses it.

## Когда запускать

Scope the request to this question about a public subject. Establish what an issue label means in the repository that uses it.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/labels and capture each relevant label's description, name and ID.
2. Apply this acceptance test. Same-named labels from forks can mean different things. Match repository and label ID.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Same-named labels from forks can mean different things. Match repository and label ID. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect a few issues where the label appears to identify local practice.

## Проверка совпадений

Same-named labels from forks can mean different things. Match repository and label ID.

## Ошибки и ограничения

Renamed labels can preserve an ID while changing their displayed name.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["Renamed labels can preserve an ID while changing their displayed name."]}
```
