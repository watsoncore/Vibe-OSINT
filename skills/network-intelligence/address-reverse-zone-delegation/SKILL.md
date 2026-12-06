---
name: address-reverse-zone-delegation
description: Compare the reverse-DNS delegation zone with the relevant address range.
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

Compare the reverse-DNS delegation zone with the relevant address range.

## Когда запускать

Scope the request to this question about a public subject. Compare the reverse-DNS delegation zone with the relevant address range.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/reverse-dns-consistency/data.json for the prefix and inspect reverse-space DNS status.
2. Apply this acceptance test. Separately record authoritative zone data and PTR data because they describe different behavior.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separately record authoritative zone data and PTR data because they describe different behavior. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Query PTR for a documented single address in the supported range.

## Проверка совпадений

Separately record authoritative zone data and PTR data because they describe different behavior.

## Ошибки и ограничения

Nested reverse delegation can omit a single host PTR.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["Nested reverse delegation can omit a single host PTR."]}
```
