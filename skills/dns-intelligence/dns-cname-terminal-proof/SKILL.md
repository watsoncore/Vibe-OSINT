---
name: dns-cname-terminal-proof
description: Verify an official alias from its public CNAME chain.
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

Verify an official alias from its public CNAME chain.

## Когда запускать

Scope the request to this question about a public subject. Verify an official alias from its public CNAME chain.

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

1. Query https://dns.google/resolve?name=www.example.com&type=CNAME and follow each terminal DNS name once with loop detection.
2. Apply this acceptance test. Keep alias owner, target and TTL and confirm all records belong to the same resolution chain.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep alias owner, target and TTL and confirm all records belong to the same resolution chain. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Resolve the terminal A and AAAA separately if a published endpoint matters.

## Проверка совпадений

Keep alias owner, target and TTL and confirm all records belong to the same resolution chain.

## Ошибки и ограничения

A recursive response can include both CNAME records and terminal data.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "www.example.com"}
```

```json
{"evidence": [], "limitations": ["A recursive response can include both CNAME records and terminal data."]}
```
