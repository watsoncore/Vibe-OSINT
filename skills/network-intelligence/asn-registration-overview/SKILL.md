---
name: asn-registration-overview
description: Determine the registry-derived name and announcing status of one ASN.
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

Determine the registry-derived name and announcing status of one ASN.

## Когда запускать

Scope the request to this question about a public subject. Determine the registry-derived name and announcing status of one ASN.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use https://stat.ripe.net/data/as-overview/data.json?resource=AS13335 and project holder and announced.
2. Apply this acceptance test. Compare holder to one public RIR RDAP autnum record, including the registry and observation date.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare holder to one public RIR RDAP autnum record, including the registry and observation date. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use the public org name as an input to an official registry search.

## Проверка совпадений

Compare holder to one public RIR RDAP autnum record, including the registry and observation date.

## Ошибки и ограничения

A routed organization can announce resources operated by others.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "AS13335"}
```

```json
{"evidence": [], "limitations": ["A routed organization can announce resources operated by others."]}
```
