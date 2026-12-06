---
name: prefix-rpki-route-status
description: Determine the ROA validation status of one observed prefix-origin pair.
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

Determine the ROA validation status of one observed prefix-origin pair.

## Когда запускать

Scope the request to this question about a public subject. Determine the ROA validation status of one observed prefix-origin pair.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use the RIPEstat rpki-validation API with resource=AS13335 and prefix=1.1.1.0/24.
2. Apply this acceptance test. Distinguish valid, invalid ASN, invalid length and unknown ROA coverage using exact parameters.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish valid, invalid ASN, invalid length and unknown ROA coverage using exact parameters. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify the covering ROA and maxLength in a second validator.

## Проверка совпадений

Distinguish valid, invalid ASN, invalid length and unknown ROA coverage using exact parameters.

## Ошибки и ограничения

Validation changes when ROAs are created or expired.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "AS13335"}
```

```json
{"evidence": [], "limitations": ["Validation changes when ROAs are created or expired."]}
```
