---
name: dns-dnskey-parent-ds
description: Check whether a public DNSSEC delegation has a parent DS aligned with
  the zone key.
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

Check whether a public DNSSEC delegation has a parent DS aligned with the zone key.

## Когда запускать

Scope the request to this question about a public subject. Check whether a public DNSSEC delegation has a parent DS aligned with the zone key.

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

1. Fetch DS and DNSKEY via a validating resolver with DNSSEC data enabled; compare key tag, algorithm and digest after recomputation.
2. Apply this acceptance test. Use a key tag and digest together. DS absence and validation failure are separate findings.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use a key tag and digest together. DS absence and validation failure are separate findings. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the timing of a published DNSSEC key rollover.

## Проверка совпадений

Use a key tag and digest together. DS absence and validation failure are separate findings.

## Ошибки и ограничения

DoH AD reflects resolver validation and is not an independent root chain computation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["DoH AD reflects resolver validation and is not an independent root chain computation."]}
```
