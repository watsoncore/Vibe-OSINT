---
name: asn-path-length-window
description: Track the distribution of BGP path lengths across selected RIS collectors.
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

Track the distribution of BGP path lengths across selected RIS collectors.

## Когда запускать

Scope the request to this question about a public subject. Track the distribution of BGP path lengths across selected RIS collectors.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/as-path-length/data.json for one ASN, then extract lengths grouped by collector or peer.
2. Apply this acceptance test. Avoid averaging different peer populations without stating the denominator and date.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Avoid averaging different peer populations without stating the denominator and date. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the cited route record for the exact resource and date.

## Проверка совпадений

Avoid averaging different peer populations without stating the denominator and date.

## Ошибки и ограничения

Averages can shift because visibility changes rather than routing policy.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "AS13335"}
```

```json
{"evidence": [], "limitations": ["Averages can shift because visibility changes rather than routing policy."]}
```
