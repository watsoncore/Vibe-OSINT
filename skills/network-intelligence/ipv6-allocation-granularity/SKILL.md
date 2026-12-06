---
name: ipv6-allocation-granularity
description: Verify a public IPv6 resource's prefix lengths before comparing address-space
  quantities.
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

Verify a public IPv6 resource's prefix lengths before comparing address-space quantities.

## Когда запускать

Scope the request to this question about a public subject. Verify a public IPv6 resource's prefix lengths before comparing address-space quantities.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Read public RDAP for one IPv6 allocation plus RIPEstat prefix overview and record each CIDR length.
2. Apply this acceptance test. Compare address counts using powers of two derived from the exact prefix length.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare address counts using powers of two derived from the exact prefix length. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the registry hierarchy if two sources display different aggregate sizes.

## Проверка совпадений

Compare address counts using powers of two derived from the exact prefix length.

## Ошибки и ограничения

IPv6 address counts do not measure deployed hosts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "2606:4700::/32"}
```

```json
{"evidence": [], "limitations": ["IPv6 address counts do not measure deployed hosts."]}
```
