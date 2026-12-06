---
name: dns-rrsig-validity-window
description: Identify the validity window of a returned DNSSEC signature.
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

Identify the validity window of a returned DNSSEC signature.

## Когда запускать

Scope the request to this question about a public subject. Identify the validity window of a returned DNSSEC signature.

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

1. Fetch RRSIGs for a signed RRset and compare signature inception and expiry in UTC.
2. Apply this acceptance test. Match covered type, signer and key tag of the expected zone. Write the resolver observation as a separate fact.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match covered type, signer and key tag of the expected zone. Write the resolver observation as a separate fact. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare signatures from another verifying resolver to check propagation during rollover.

## Проверка совпадений

Match covered type, signer and key tag of the expected zone. Write the resolver observation as a separate fact.

## Ошибки и ограничения

Presence of an RRSIG alone cannot establish that the signature validates.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Presence of an RRSIG alone cannot establish that the signature validates."]}
```
