---
name: dns-dmarc-policy-scope
description: Verify the published policy, subdomain policy and rollout percentage
  in a DMARC record.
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

Verify the published policy, subdomain policy and rollout percentage in a DMARC record.

## Когда запускать

Scope the request to this question about a public subject. Verify the published policy, subdomain policy and rollout percentage in a DMARC record.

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

1. Query TXT at _dmarc.{domain} and parse v, p, sp and pct without contacting report destinations.
2. Apply this acceptance test. Distinguish a missing sp tag that inherits p from an explicitly published subdomain policy.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish a missing sp tag that inherits p from an explicitly published subdomain policy. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the organizational domain policy if the subdomain record is absent.

## Проверка совпадений

Distinguish a missing sp tag that inherits p from an explicitly published subdomain policy.

## Ошибки и ограничения

Published policy alone has no evidence of delivery behavior.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Published policy alone has no evidence of delivery behavior."]}
```
