---
name: dns-https-record-interpretation
description: Read HTTPS service-binding parameters published for one public DNS name.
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

Read HTTPS service-binding parameters published for one public DNS name.

## Когда запускать

Scope the request to this question about a public subject. Read HTTPS service-binding parameters published for one public DNS name.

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

1. Query DoH type=65 and record priority, target and parameters such as alpn or ipv4hint.
2. Apply this acceptance test. Identify AliasMode using priority zero. Treat address hints as hints rather than final answers.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Identify AliasMode using priority zero. Treat address hints as hints rather than final answers. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the bound service target or A/AAAA and published protocol documentation.

## Проверка совпадений

Identify AliasMode using priority zero. Treat address hints as hints rather than final answers.

## Ошибки и ограничения

A resolver or client can omit support for newer parameters.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["A resolver or client can omit support for newer parameters."]}
```
