---
name: repo-topic-ownership-review
description: Determine whether a discoverability topic is maintained by a repository's
  owner.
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

Determine whether a discoverability topic is maintained by a repository's owner.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a discoverability topic is maintained by a repository's owner.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/psf/requests/topics and note the collection time and canonical slug.
2. Apply this acceptance test. Treat topic name as project metadata. Check repository description and docs for matching domain claims.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat topic name as project metadata. Check repository description and docs for matching domain claims. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare primary project terminology in README or package registry.

## Проверка совпадений

Treat topic name as project metadata. Check repository description and docs for matching domain claims.

## Ошибки и ограничения

A topic can be broad or marketing-oriented.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["A topic can be broad or marketing-oriented."]}
```
