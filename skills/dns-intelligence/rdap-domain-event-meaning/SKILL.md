---
name: rdap-domain-event-meaning
description: Distinguish creation, update, renewal and expiry dates from RDAP domain
  events.
version: 1.0.0
category: dns-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - dns-over-https
  - browser
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Distinguish creation, update, renewal and expiry dates from RDAP domain events.

## Когда запускать

Scope the request to this question about a public subject. Distinguish creation, update, renewal and expiry dates from RDAP domain events.

## Входные данные

`subject` is a public DNS name or published selector with its exact scope. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `dns-over-https`, `browser`.

- [Primary documentation 1](https://developers.google.com/speed/public-dns/docs/doh/json)
- [Primary documentation 2](https://www.iana.org/assignments/rdap-dns/)
- [Primary documentation 3](https://www.rfc-editor.org/rfc/rfc9083)
- [Primary documentation 4](https://sslmate.com/ct_search_api/)
- [Primary documentation 5](https://datatracker.ietf.org/doc/html/rfc4035)

## Порядок исследования

1. Read events of the exact domain object and index by eventAction; keep eventActor only when it is a public institutional role.
2. Apply this acceptance test. Match event action to date and exact domain handle before comparing across exports.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match event action to date and exact domain handle before comparing across exports. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check registry event definitions and a past archival capture if the dates disagree.

## Проверка совпадений

Match event action to date and exact domain handle before comparing across exports.

## Ошибки и ограничения

Different registries can omit event types, and registration can recur.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Different registries can omit event types, and registration can recur."]}
```
