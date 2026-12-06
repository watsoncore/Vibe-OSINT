---
name: asn-country-resource-count
description: Count registry-associated ASNs using a country-code resource table.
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

Count registry-associated ASNs using a country-code resource table.

## Когда запускать

Scope the request to this question about a public subject. Count registry-associated ASNs using a country-code resource table.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use /data/country-asns/data.json?resource=NL and inspect routed and non-routed definitions.
2. Apply this acceptance test. Check the country attached to registration instead of caller or traffic location.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check the country attached to registration instead of caller or traffic location. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare /data/country-resource-list/data.json?resource=NL for the related resource category.

## Проверка совпадений

Check the country attached to registration instead of caller or traffic location.

## Ошибки и ограничения

Country associations are statistical and can be coarse.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "NL"}
```

```json
{"evidence": [], "limitations": ["Country associations are statistical and can be coarse."]}
```
