---
name: dns-mx-transport-security-records
description: Document MTA-STS and TLS reporting records for a public mail domain.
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

Document MTA-STS and TLS reporting records for a public mail domain.

## Когда запускать

Scope the request to this question about a public subject. Document MTA-STS and TLS reporting records for a public mail domain.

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

1. Read _mta-sts and _smtp._tls TXT, then open the documented MTA-STS policy URL if it is published.
2. Apply this acceptance test. Validate version tags and compare the policy's MX patterns with the actual public MX set.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Validate version tags and compare the policy's MX patterns with the actual public MX set. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check policy mode and max_age separately from the TLS report URI.

## Проверка совпадений

Validate version tags and compare the policy's MX patterns with the actual public MX set.

## Ошибки и ограничения

Published transport policy and delivery outcomes describe different evidence.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Published transport policy and delivery outcomes describe different evidence."]}
```
