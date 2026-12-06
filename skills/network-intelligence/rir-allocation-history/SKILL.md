---
name: rir-allocation-history
description: Place one allocation prefix in a RIR statistical file timeline.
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

Place one allocation prefix in a RIR statistical file timeline.

## Когда запускать

Scope the request to this question about a public subject. Place one allocation prefix in a RIR statistical file timeline.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Read /data/allocation-history/data.json with the public prefix and compare the registry delegation source date.
2. Apply this acceptance test. Keep the exact allocated size and original assigned status separately from subsequent transfers.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep the exact allocated size and original assigned status separately from subsequent transfers. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read the current authorized RDAP response for the matched RIR.

## Проверка совпадений

Keep the exact allocated size and original assigned status separately from subsequent transfers.

## Ошибки и ограничения

Historical registry statistics are revised and lack view of all internal reassignments.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["Historical registry statistics are revised and lack view of all internal reassignments."]}
```
