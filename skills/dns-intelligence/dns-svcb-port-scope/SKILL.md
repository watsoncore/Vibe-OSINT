---
name: dns-svcb-port-scope
description: Interpret a documented service's DNS SVCB target and port.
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

Interpret a documented service's DNS SVCB target and port.

## Когда запускать

Scope the request to this question about a public subject. Interpret a documented service's DNS SVCB target and port.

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

1. Query type=64 for the exact documented owner, and read priority and mandatory parameters.
2. Apply this acceptance test. Note the difference between default path and alternate port. Query the published endpoint metadata already available.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Note the difference between default path and alternate port. Query the published endpoint metadata already available. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the result with official vendor protocol documentation.

## Проверка совпадений

Note the difference between default path and alternate port. Query the published endpoint metadata already available.

## Ошибки и ограничения

SVCB can describe alternatives rather than a single mandatory endpoint.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["SVCB can describe alternatives rather than a single mandatory endpoint."]}
```
