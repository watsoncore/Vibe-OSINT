---
name: repo-git-submodule-provenance
description: Determine whether a project path is a submodule and exactly what it references.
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

Determine whether a project path is a submodule and exactly what it references.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a project path is a submodule and exactly what it references.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Inspect GET /repos/{owner}/{repo}/git/trees/{sha} for mode 160000 and read .gitmodules at the same ref.
2. Apply this acceptance test. Join the gitlink commit with the configured repository URL and path.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Join the gitlink commit with the configured repository URL and path. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify the referenced commit in the actual submodule repository if public.

## Проверка совпадений

Join the gitlink commit with the configured repository URL and path.

## Ошибки и ограничения

A submodule URL can be relative or inaccessible.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["A submodule URL can be relative or inaccessible."]}
```
