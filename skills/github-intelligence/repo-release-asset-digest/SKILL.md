---
name: repo-release-asset-digest
description: Tie a downloadable release artifact to the digest published by GitHub.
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

Tie a downloadable release artifact to the digest published by GitHub.

## Когда запускать

Scope the request to this question about a public subject. Tie a downloadable release artifact to the digest published by GitHub.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read GET /repos/{owner}/{repo}/releases/tags/{tag}; inspect assets without executing them.
2. Apply this acceptance test. Match asset name, size and digest to the documented artifact for the intended platform.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match asset name, size and digest to the documented artifact for the intended platform. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the digest with a separately published checksum or signature.

## Проверка совпадений

Match asset name, size and digest to the documented artifact for the intended platform.

## Ошибки и ограничения

Older releases may lack an asset digest field.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "cli/cli v2.80.0"}
```

```json
{"evidence": [], "limitations": ["Older releases may lack an asset digest field."]}
```
