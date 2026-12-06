---
name: dns-soa-negative-cache
description: Determine how long a resolver may keep a negative response for one zone.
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

Determine how long a resolver may keep a negative response for one zone.

## Когда запускать

Scope the request to this question about a public subject. Determine how long a resolver may keep a negative response for one zone.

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

1. Obtain the SOA in the negative response authority section and compare that record TTL with SOA.MINIMUM.
2. Apply this acceptance test. Retain the smaller cache value plus status and qtype. Distinguish NXDOMAIN and NODATA.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Retain the smaller cache value plus status and qtype. Distinguish NXDOMAIN and NODATA. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Repeat using an independent resolver after the indicated cache window.

## Проверка совпадений

Retain the smaller cache value plus status and qtype. Distinguish NXDOMAIN and NODATA.

## Ошибки и ограничения

Recursive resolvers can cap cache durations.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Recursive resolvers can cap cache durations."]}
```
