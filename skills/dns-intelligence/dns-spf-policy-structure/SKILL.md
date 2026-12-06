---
name: dns-spf-policy-structure
description: Interpret the structure of one published SPF policy without testing deliverability.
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

Interpret the structure of one published SPF policy without testing deliverability.

## Когда запускать

Scope the request to this question about a public subject. Interpret the structure of one published SPF policy without testing deliverability.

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

1. Query root TXT and select only the record starting v=spf1. Join quoted chunks before examining mechanisms.
2. Apply this acceptance test. Verify a single SPF policy and record the ALL qualifier and include or redirect semantics.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify a single SPF policy and record the ALL qualifier and include or redirect semantics. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read the RFC-linked include policy as a separate source if needed.

## Проверка совпадений

Verify a single SPF policy and record the ALL qualifier and include or redirect semantics.

## Ошибки и ограничения

SPF evaluates the envelope sender and can exceed DNS lookup limits.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["SPF evaluates the envelope sender and can exceed DNS lookup limits."]}
```
