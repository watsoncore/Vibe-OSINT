---
name: prefix-origin-history
description: Document transitions in observed BGP origin for one public prefix.
version: 1.0.0
category: network-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - ripestat
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Document transitions in observed BGP origin for one public prefix.

## Когда запускать

Scope the request to this question about a public subject. Document transitions in observed BGP origin for one public prefix.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/routing-history/data.json?resource=1.1.1.0/24 and a bounded date window; inspect by-origin timelines.
2. Apply this acceptance test. Compare adjacent origin intervals and distinguish overlap from a replacement on a common UTC date.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare adjacent origin intervals and distinguish overlap from a replacement on a common UTC date. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use a historical BGP state snapshot near the transition.

## Проверка совпадений

Compare adjacent origin intervals and distinguish overlap from a replacement on a common UTC date.

## Ошибки и ограничения

Sparse collector observations can produce gaps.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["Sparse collector observations can produce gaps."]}
```
