---
name: rdap-registry-registrar-boundary
description: Identify which actors a domain RDAP response describes.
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

Identify which actors a domain RDAP response describes.

## Когда запускать

Scope the request to this question about a public subject. Identify which actors a domain RDAP response describes.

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

1. Find the IANA bootstrap service, query the exact A-label, and review entities limited to registrar and registry roles.
2. Apply this acceptance test. Record delegated server and role name separately from DNS NS or service operator.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record delegated server and role name separately from DNS NS or service operator. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow a documented RDAP related link as a separate provenance record.

## Проверка совпадений

Record delegated server and role name separately from DNS NS or service operator.

## Ошибки и ограничения

An entity display name may be redacted or absent.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["An entity display name may be redacted or absent."]}
```
