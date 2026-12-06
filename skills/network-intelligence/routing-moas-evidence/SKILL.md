---
name: routing-moas-evidence
description: Verify that more than one origin was visible at the same time for a public
  prefix.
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

Verify that more than one origin was visible at the same time for a public prefix.

## Когда запускать

Scope the request to this question about a public subject. Verify that more than one origin was visible at the same time for a public prefix.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use routing-history origin intervals and a contemporaneous BGP-state snapshot for the same exact prefix.
2. Apply this acceptance test. Require overlapping observations on independent peers or show exact peer evidence for each origin.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require overlapping observations on independent peers or show exact peer evidence for each origin. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check anycast or planned migration announcements from the network operator.

## Проверка совпадений

Require overlapping observations on independent peers or show exact peer evidence for each origin.

## Ошибки и ограничения

Multiple origins can be expected and do not establish hijacking.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.0/24"}
```

```json
{"evidence": [], "limitations": ["Multiple origins can be expected and do not establish hijacking."]}
```
