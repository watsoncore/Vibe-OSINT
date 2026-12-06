---
name: ct-duplicate-precertificate-control
description: Deduplicate certificates and precertificates in a public log review.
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

Deduplicate certificates and precertificates in a public log review.

## Когда запускать

Scope the request to this question about a public subject. Deduplicate certificates and precertificates in a public log review.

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

1. List public CT issuances for the exact host and group by certificate fingerprint or stable issuance ID across logs.
2. Apply this acceptance test. Distinguish distinct fingerprints from repeated log observations and pre-cert entries.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish distinct fingerprints from repeated log observations and pre-cert entries. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use the certificate's issuer and serial as a secondary comparison when hashes differ.

## Проверка совпадений

Distinguish distinct fingerprints from repeated log observations and pre-cert entries.

## Ошибки и ограничения

A repeated CT log sighting is evidence of visibility, not an additional certificate deployment.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["A repeated CT log sighting is evidence of visibility, not an additional certificate deployment."]}
```
