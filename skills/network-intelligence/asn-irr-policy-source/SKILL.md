---
name: asn-irr-policy-source
description: Identify which public routing registry publishes a given aut-num object.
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

Identify which public routing registry publishes a given aut-num object.

## Когда запускать

Scope the request to this question about a public subject. Identify which public routing registry publishes a given aut-num object.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Read RIPEstat Whois for the ASN and preserve each record's source attribute and object type.
2. Apply this acceptance test. Separate IRR routing-policy sources from RIR organization records.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate IRR routing-policy sources from RIR organization records. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the stated IRR source for the exact aut-num object.

## Проверка совпадений

Separate IRR routing-policy sources from RIR organization records.

## Ошибки и ограничения

One public aggregate lookup can include stale overlapping objects.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "AS13335"}
```

```json
{"evidence": [], "limitations": ["One public aggregate lookup can include stale overlapping objects."]}
```
