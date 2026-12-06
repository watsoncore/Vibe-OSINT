---
name: region-prefix-allocation-span
description: Identify address-space hierarchy around one publicly announced block.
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

Identify address-space hierarchy around one publicly announced block.

## Когда запускать

Scope the request to this question about a public subject. Identify address-space hierarchy around one publicly announced block.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/address-space-hierarchy/data.json for the exact prefix and inspect less and more specific records.
2. Apply this acceptance test. Check the relationship by CIDR containment instead of textual string prefix.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check the relationship by CIDR containment instead of textual string prefix. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify the bounding RIR registration using RDAP.

## Проверка совпадений

Check the relationship by CIDR containment instead of textual string prefix.

## Ошибки и ограничения

Registry delegation may contain multiple nested administrative levels.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["Registry delegation may contain multiple nested administrative levels."]}
```
