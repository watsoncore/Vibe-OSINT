---
name: dns-resolver-split-observation
description: Record answer differences across two public recursive resolvers for one
  published name.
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

Record answer differences across two public recursive resolvers for one published name.

## Когда запускать

Scope the request to this question about a public subject. Record answer differences across two public recursive resolvers for one published name.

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

1. Query identical question type via Google DoH and an independent public resolver within the same minute.
2. Apply this acceptance test. Compare Status, owner, TTL range and data. Distinguish actual geographic routing from cache drift with a second capture.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare Status, owner, TTL range and data. Distinguish actual geographic routing from cache drift with a second capture. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check authoritative response data if the discrepancy persists.

## Проверка совпадений

Compare Status, owner, TTL range and data. Distinguish actual geographic routing from cache drift with a second capture.

## Ошибки и ограничения

Resolver viewpoints and cache ages alter results without requiring different zone data.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Resolver viewpoints and cache ages alter results without requiring different zone data."]}
```
