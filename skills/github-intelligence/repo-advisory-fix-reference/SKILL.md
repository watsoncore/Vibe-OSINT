---
name: repo-advisory-fix-reference
description: Document the official patched versions in a public project advisory.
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

Document the official patched versions in a public project advisory.

## Когда запускать

Scope the request to this question about a public subject. Document the official patched versions in a public project advisory.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Open the project's GitHub Security Advisories or use GET /repos/{owner}/{repo}/security-advisories when available.
2. Apply this acceptance test. Extract GHSA or CVE identifiers, patched versions and publish date. Corroborate by release tag.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Extract GHSA or CVE identifiers, patched versions and publish date. Corroborate by release tag. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the upstream changelog for the remediation announcement.

## Проверка совпадений

Extract GHSA or CVE identifiers, patched versions and publish date. Corroborate by release tag.

## Ошибки и ограничения

A package ecosystem and repository can use different version names.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["A package ecosystem and repository can use different version names."]}
```
