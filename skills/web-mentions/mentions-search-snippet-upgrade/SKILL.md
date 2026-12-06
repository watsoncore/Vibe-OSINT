---
name: mentions-search-snippet-upgrade
description: Promote a search snippet to a primary-source observation.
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

Promote a search snippet to a primary-source observation.

## Когда запускать

Scope the request to this question about a public subject. Promote a search snippet to a primary-source observation.

## Входные данные

`subject` is a public organization, project, product or publicly documented event. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `web-search`, `brave-search`, `tgstat`, `llm`.

- [Primary documentation 1](https://api-dashboard.search.brave.com/documentation/services/web-search)
- [Primary documentation 2](https://api-dashboard.search.brave.com/documentation/services/llm-context)
- [Primary documentation 3](https://api.tgstat.ru/docs/ru/posts/search.html)
- [Primary documentation 4](https://schema.org/Article)

## Порядок исследования

1. Open permitted public result and verify whole paragraph and author context.
2. Apply this acceptance test. Retain indexed-excerpt status if text cannot be found.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Retain indexed-excerpt status if text cannot be found. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Try a dated public archive of the exact URL.

## Проверка совпадений

Retain indexed-excerpt status if text cannot be found.

## Ошибки и ограничения

Search engines can stitch fragments from multiple paragraphs.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "OpenStreetMap"}
```

```json
{"evidence": [], "limitations": ["Search engines can stitch fragments from multiple paragraphs."]}
```
