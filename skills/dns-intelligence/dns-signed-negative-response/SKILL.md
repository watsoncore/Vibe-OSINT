---
name: dns-signed-negative-response
description: Verify a signed denial for a documented absent name using a DNSSEC-aware
  tool.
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

Verify a signed denial for a documented absent name using a DNSSEC-aware tool.

## Когда запускать

Scope the request to this question about a public subject. Verify a signed denial for a documented absent name using a DNSSEC-aware tool.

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

1. Capture the negative answer including status, signer and NSEC/NSEC3 evidence for the given lookup.
2. Apply this acceptance test. Use the validating resolver's result instead of walking NSEC chains or inferring names from hashes.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use the validating resolver's result instead of walking NSEC chains or inferring names from hashes. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare SOA and denial timing during a planned update.

## Проверка совпадений

Use the validating resolver's result instead of walking NSEC chains or inferring names from hashes.

## Ошибки и ограничения

NXDOMAIN and an existing owner with no answer for the requested type are distinct.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["NXDOMAIN and an existing owner with no answer for the requested type are distinct."]}
```
