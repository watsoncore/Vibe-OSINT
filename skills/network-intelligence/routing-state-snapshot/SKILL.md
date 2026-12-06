---
name: routing-state-snapshot
description: Capture the AS paths RIS reported for a prefix at a point in time.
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

Capture the AS paths RIS reported for a prefix at a point in time.

## Когда запускать

Scope the request to this question about a public subject. Capture the AS paths RIS reported for a prefix at a point in time.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/bgp-state/data.json with resource=1.1.1.0/24 and timestamp at a UTC capture date.
2. Apply this acceptance test. Keep source collector and peer visible beside each path and confirm target_prefix.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep source collector and peer visible beside each path and confirm target_prefix. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read the updates just before and after the timestamp to establish direction of change.

## Проверка совпадений

Keep source collector and peer visible beside each path and confirm target_prefix.

## Ошибки и ограничения

A point snapshot can miss changes between updates.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["A point snapshot can miss changes between updates."]}
```
