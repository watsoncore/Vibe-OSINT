---
name: repo-pages-deployment-status
description: Check whether a public repository advertises GitHub Pages and identify
  the visible deployment.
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

Check whether a public repository advertises GitHub Pages and identify the visible deployment.

## Когда запускать

Scope the request to this question about a public subject. Check whether a public repository advertises GitHub Pages and identify the visible deployment.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/pages if permitted and cross-check the public landing URL.
2. Apply this acceptance test. Match source branch or workflow build to a public URL and record the time the URL was observed.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match source branch or workflow build to a public URL and record the time the URL was observed. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the GitHub Pages workflow run and later deployments.

## Проверка совпадений

Match source branch or workflow build to a public URL and record the time the URL was observed.

## Ошибки и ограничения

The endpoint may require repository access even when the site is public.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["The endpoint may require repository access even when the site is public."]}
```
