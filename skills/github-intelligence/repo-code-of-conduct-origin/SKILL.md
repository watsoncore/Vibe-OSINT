---
name: repo-code-of-conduct-origin
description: Identify where a public project keeps its contributor conduct policy.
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

Identify where a public project keeps its contributor conduct policy.

## Когда запускать

Scope the request to this question about a public subject. Identify where a public project keeps its contributor conduct policy.

## Входные данные

`subject` is a public repository slug owner/repo, or the exact tag or issue number named in the task. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`github-rest`, `gh`.

- [Primary documentation 1](https://docs.github.com/en/rest)
- [Primary documentation 2](https://docs.github.com/en/rest/repos)
- [Primary documentation 3](https://docs.github.com/en/rest/actions)
- [Primary documentation 4](https://docs.github.com/en/rest/licenses)

## Порядок исследования

1. Read community/profile for files.code_of_conduct and open the linked policy.
2. Apply this acceptance test. Compare the repository, ref and blob identity with the original code-of-conduct project before attributing authorship.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare the repository, ref and blob identity with the original code-of-conduct project before attributing authorship. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Record project-specific modifications from the actual file history.

## Проверка совпадений

Compare the repository, ref and blob identity with the original code-of-conduct project before attributing authorship.

## Ошибки и ограничения

A template title alone cannot identify local variations.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "psf/requests"}
```

```json
{"evidence": [], "limitations": ["A template title alone cannot identify local variations."]}
```
