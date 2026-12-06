---
name: repo-release-prerelease-audit
description: Determine whether a version was intentionally published as a prerelease.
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

Determine whether a version was intentionally published as a prerelease.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a version was intentionally published as a prerelease.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/releases/tags/{tag} and record prerelease, draft and published_at.
2. Apply this acceptance test. Check that prerelease is an explicit API boolean instead of inferring it from a tag suffix.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check that prerelease is an explicit API boolean instead of inferring it from a tag suffix. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the tagged CHANGELOG entry and the next stable release.

## Проверка совпадений

Check that prerelease is an explicit API boolean instead of inferring it from a tag suffix.

## Ошибки и ограничения

A tag can exist without any Release record.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests v2.34.2"}
```

```json
{"evidence": [], "limitations": ["A tag can exist without any Release record."]}
```
