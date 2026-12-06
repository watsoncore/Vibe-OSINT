---
name: route-prefix-as-consistency
description: See how observed prefix-origin pairings differ from IRR registration.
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

See how observed prefix-origin pairings differ from IRR registration.

## Когда запускать

Scope the request to this question about a public subject. See how observed prefix-origin pairings differ from IRR registration.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/prefix-routing-consistency/data.json on the exact prefix and inspect in_bgp and in_whois fields.
2. Apply this acceptance test. Compare the prefix length and ASN explicitly for every mismatch.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare the prefix length and ASN explicitly for every mismatch. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the relevant route object in its named registry.

## Проверка совпадений

Compare the prefix length and ASN explicitly for every mismatch.

## Ошибки и ограничения

A stale IRR object does not itself prove a routing incident.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["A stale IRR object does not itself prove a routing incident."]}
```
