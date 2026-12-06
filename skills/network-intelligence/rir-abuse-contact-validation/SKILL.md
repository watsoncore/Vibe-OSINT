---
name: rir-abuse-contact-validation
description: Confirm the official abuse-report routing address for a delegated range
  without sending mail.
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

Confirm the official abuse-report routing address for a delegated range without sending mail.

## Когда запускать

Scope the request to this question about a public subject. Confirm the official abuse-report routing address for a delegated range without sending mail.

## Входные данные

`subject` is a public ASN, IP or allocation documented in the query, with UTC dates where applicable. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `ripestat`.

- [Primary documentation 1](https://stat.ripe.net/docs/data-api/api-endpoints/network-info)
- [Primary documentation 2](https://stat.ripe.net/docs/data-api/api-endpoints/as-overview)
- [Primary documentation 3](https://stat.ripe.net/docs/data-api/api-endpoints/routing-history)
- [Primary documentation 4](https://stat.ripe.net/docs/data-api/api-endpoints/announced-prefixes)

## Порядок исследования

1. Use RIPEstat /data/abuse-contact-finder/data.json with the IP, then validate the role contact from registry scope.
2. Apply this acceptance test. Prefer role mailbox and record source network range. Exclude individual staff details.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Prefer role mailbox and record source network range. Exclude individual staff details. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the published provider abuse page before preparing a report.

## Проверка совпадений

Prefer role mailbox and record source network range. Exclude individual staff details.

## Ошибки и ограничения

Contacts may be missing or deferred to another authority.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.1"}
```

```json
{"evidence": [], "limitations": ["Contacts may be missing or deferred to another authority."]}
```
