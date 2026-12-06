---
name: dns-tlsa-public-association
description: Interpret one published TLSA record and certificate association.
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

Interpret one published TLSA record and certificate association.

## Когда запускать

Scope the request to this question about a public subject. Interpret one published TLSA record and certificate association.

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

1. Query type=52 for the publicly documented _port._transport host and decode usage, selector and matching type.
2. Apply this acceptance test. Verify the owner name and compare the appropriate certificate or SPKI digest from supplied evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify the owner name and compare the appropriate certificate or SPKI digest from supplied evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check DNSSEC validation for the exact RRset if assessing DANE.

## Проверка совпадений

Verify the owner name and compare the appropriate certificate or SPKI digest from supplied evidence.

## Ошибки и ограничения

The record has no useful authentication guarantee without the corresponding DNSSEC context.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["The record has no useful authentication guarantee without the corresponding DNSSEC context."]}
```
