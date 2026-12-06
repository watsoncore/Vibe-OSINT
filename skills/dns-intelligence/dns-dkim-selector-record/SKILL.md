---
name: dns-dkim-selector-record
description: Confirm the published DNS record of a documented DKIM signing selector.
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

Confirm the published DNS record of a documented DKIM signing selector.

## Когда запускать

Scope the request to this question about a public subject. Confirm the published DNS record of a documented DKIM signing selector.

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

1. Obtain selector from an authorized public message header or docs, then query {selector}._domainkey.{domain} TXT or CNAME.
2. Apply this acceptance test. Record the expected selector, d domain binding and whether p is empty for revocation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record the expected selector, d domain binding and whether p is empty for revocation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the public message's Authentication-Results header for the observation closest to delivery.

## Проверка совпадений

Record the expected selector, d domain binding and whether p is empty for revocation.

## Ошибки и ограничения

Selectors vary by sender and should not be guessed from unrelated brands.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com published selector"}
```

```json
{"evidence": [], "limitations": ["Selectors vary by sender and should not be guessed from unrelated brands."]}
```
