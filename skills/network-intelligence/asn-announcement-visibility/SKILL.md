---
name: asn-announcement-visibility
description: Observe which prefixes RIS sees announced by an ASN during the requested
  interval.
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

Observe which prefixes RIS sees announced by an ASN during the requested interval.

## Когда запускать

Scope the request to this question about a public subject. Observe which prefixes RIS sees announced by an ASN during the requested interval.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/announced-prefixes/data.json with resource and explicit starttime/endtime. Retain the prefix timeline.
2. Apply this acceptance test. Check visible spans and any minimum peer visibility parameter before comparing counts.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check visible spans and any minimum peer visibility parameter before comparing counts. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up the target prefix separately through routing-history.

## Проверка совпадений

Check visible spans and any minimum peer visibility parameter before comparing counts.

## Ошибки и ограничения

Visibility at RIS peers is different from registry allocation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "AS13335"}
```

```json
{"evidence": [], "limitations": ["Visibility at RIS peers is different from registry allocation."]}
```
