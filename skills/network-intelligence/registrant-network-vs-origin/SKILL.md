---
name: registrant-network-vs-origin
description: Avoid confusing the publicly registered holder with traffic origin in
  a case report.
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

Avoid confusing the publicly registered holder with traffic origin in a case report.

## Когда запускать

Scope the request to this question about a public subject. Avoid confusing the publicly registered holder with traffic origin in a case report.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Read a RIR RDAP network response and the RIPEstat network-info result for the same single IP.
2. Apply this acceptance test. Use separate graph relations for registration and announcement. Match prefixes by containment.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use separate graph relations for registration and announcement. Match prefixes by containment. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify the origin's own AS Overview entry as an independent display source.

## Проверка совпадений

Use separate graph relations for registration and announcement. Match prefixes by containment.

## Ошибки и ограничения

All three records may refer to different organizations legitimately.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.1"}
```

```json
{"evidence": [], "limitations": ["All three records may refer to different organizations legitimately."]}
```
