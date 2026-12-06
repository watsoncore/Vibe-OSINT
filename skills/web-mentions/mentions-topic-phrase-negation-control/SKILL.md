---
name: mentions-topic-phrase-negation-control
description: Avoid confusing discussion of an allegation with confirmation.
version: 1.0.0
category: web-mentions
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - web-search
  - brave-search
  - tgstat
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Avoid confusing discussion of an allegation with confirmation.

## Когда запускать

Scope the request to this question about a public subject. Avoid confusing discussion of an allegation with confirmation.

## Входные данные

`subject` is a public organization, project, product or publicly documented event. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `web-search`, `brave-search`, `tgstat`, `llm`.

- [Primary documentation 1](https://api-dashboard.search.brave.com/documentation/services/web-search)
- [Primary documentation 2](https://api-dashboard.search.brave.com/documentation/services/llm-context)
- [Primary documentation 3](https://api.tgstat.ru/docs/ru/posts/search.html)
- [Primary documentation 4](https://schema.org/Article)

## Порядок исследования

1. Read adjacent words, qualifiers and attribution in the full public source.
2. Apply this acceptance test. Require text actually asserting the precise claim.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require text actually asserting the precise claim. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find the official document cited by the article.

## Проверка совпадений

Require text actually asserting the precise claim.

## Ошибки и ограничения

Mentions can be ironic, tentative or negated.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "OpenStreetMap"}
```

```json
{"evidence": [], "limitations": ["Mentions can be ironic, tentative or negated."]}
```
