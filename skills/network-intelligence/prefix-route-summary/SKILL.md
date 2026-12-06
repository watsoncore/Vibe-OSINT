---
name: prefix-route-summary
description: Compare observed route origin with the registered netblock in an allocation
  report.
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

Compare observed route origin with the registered netblock in an allocation report.

## Когда запускать

Scope the request to this question about a public subject. Compare observed route origin with the registered netblock in an allocation report.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use RIPEstat /data/prefix-overview/data.json for the exact prefix and relevant RIR RDAP for the allocation.
2. Apply this acceptance test. Store exact-resource flag and announced origin separately from registry entities.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Store exact-resource flag and announced origin separately from registry entities. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Query RIPEstat network-info for a representative IP value within the prefix.

## Проверка совпадений

Store exact-resource flag and announced origin separately from registry entities.

## Ошибки и ограничения

The most specific route and bounding allocation can differ.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["The most specific route and bounding allocation can differ."]}
```
