---
name: repo-tag-target-peeling
description: Resolve an annotated tag through its tagged object to the associated
  commit.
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

Resolve an annotated tag through its tagged object to the associated commit.

## Когда запускать

Scope the request to this question about a public subject. Resolve an annotated tag through its tagged object to the associated commit.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/git/ref/tags/v2.34.2 and follow GET /git/tags/{sha} when object.type is tag.
2. Apply this acceptance test. Preserve the ref SHA and peeled commit SHA. A tag object and a commit object have distinct meanings.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Preserve the ref SHA and peeled commit SHA. A tag object and a commit object have distinct meanings. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the peeled SHA with the release's documented source revision.

## Проверка совпадений

Preserve the ref SHA and peeled commit SHA. A tag object and a commit object have distinct meanings.

## Ошибки и ограничения

A moved tag can change today’s target and leave old releases unchanged.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests v2.34.2"}
```

```json
{"evidence": [], "limitations": ["A moved tag can change today’s target and leave old releases unchanged."]}
```
