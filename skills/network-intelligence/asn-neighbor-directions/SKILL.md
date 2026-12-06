---
name: asn-neighbor-directions
description: Check which AS neighbors are observed for an ASN and how the collector
  describes direction.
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

Check which AS neighbors are observed for an ASN and how the collector describes direction.

## Когда запускать

Scope the request to this question about a public subject. Check which AS neighbors are observed for an ASN and how the collector describes direction.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/asn-neighbours/data.json?resource=AS13335 and read neighbour_asc and relation fields.
2. Apply this acceptance test. A collector path is an observation separate from contracts, transit agreements or ownership.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. A collector path is an observation separate from contracts, transit agreements or ownership. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review the same observation on a known historical timestamp if the relationship matters.

## Проверка совпадений

A collector path is an observation separate from contracts, transit agreements or ownership.

## Ошибки и ограничения

Route collectors cannot see all commercial links.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "AS13335"}
```

```json
{"evidence": [], "limitations": ["Route collectors cannot see all commercial links."]}
```
