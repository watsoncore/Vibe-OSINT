---
name: mentions-telegram-forward-origin
description: Trace a public Telegram repost to its publicly linked original.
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

Trace a public Telegram repost to its publicly linked original.

## Когда запускать

Scope the request to this question about a public subject. Trace a public Telegram repost to its publicly linked original.

## Входные данные

`subject` is a public organization, project, product or publicly documented event. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `web-search`, `brave-search`, `tgstat`, `llm`.

- [Primary documentation 1](https://api-dashboard.search.brave.com/documentation/services/web-search)
- [Primary documentation 2](https://api-dashboard.search.brave.com/documentation/services/llm-context)
- [Primary documentation 3](https://api.tgstat.ru/docs/ru/posts/search.html)
- [Primary documentation 4](https://schema.org/Article)

## Порядок исследования

1. Open forward attribution and compare source post ID, date and wording.
2. Apply this acceptance test. Keep originating and forwarding channels distinct.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep originating and forwarding channels distinct. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Find the earliest first-party publication if attribution is unavailable.

## Проверка совпадений

Keep originating and forwarding channels distinct.

## Ошибки и ограничения

Original message may no longer be reachable.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "OpenStreetMap"}
```

```json
{"evidence": [], "limitations": ["Original message may no longer be reachable."]}
```
