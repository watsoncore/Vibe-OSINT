---
name: bgp-visibility-denominator
description: Audit the denominator behind a publicly reported route visibility percentage.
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

Audit the denominator behind a publicly reported route visibility percentage.

## Когда запускать

Scope the request to this question about a public subject. Audit the denominator behind a publicly reported route visibility percentage.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Open RIPEstat Routing Status for the prefix; record visibility peers seeing and total peers at that date.
2. Apply this acceptance test. Use the same address family and data collector set across measurements.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use the same address family and data collector set across measurements. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review a second date for collector population shifts.

## Проверка совпадений

Use the same address family and data collector set across measurements.

## Ошибки и ограничения

RIS visibility differs from global Internet reachability.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["RIS visibility differs from global Internet reachability."]}
```
