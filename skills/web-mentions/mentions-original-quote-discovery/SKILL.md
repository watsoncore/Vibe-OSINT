---
name: mentions-original-quote-discovery
description: Find the primary publication behind a circulating quotation.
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

Find the primary publication behind a circulating quotation.

## Когда запускать

Scope the request to this question about a public subject. Find the primary publication behind a circulating quotation.

## Входные данные

`subject` is a public organization, project, product or publicly documented event. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `web-search`, `brave-search`, `tgstat`, `llm`.

- [Primary documentation 1](https://api-dashboard.search.brave.com/documentation/services/web-search)
- [Primary documentation 2](https://api-dashboard.search.brave.com/documentation/services/llm-context)
- [Primary documentation 3](https://api.tgstat.ru/docs/ru/posts/search.html)
- [Primary documentation 4](https://schema.org/Article)

## Порядок исследования

1. Search a distinctive short phrase in quotes with a stable entity or date.
2. Apply this acceptance test. Check exact quotation including attribution and negation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check exact quotation including attribution and negation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare first confirmed archive capture of the primary source.

## Проверка совпадений

Check exact quotation including attribution and negation.

## Ошибки и ограничения

Search result ordering does not establish chronology.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "OpenStreetMap"}
```

```json
{"evidence": [], "limitations": ["Search result ordering does not establish chronology."]}
```
