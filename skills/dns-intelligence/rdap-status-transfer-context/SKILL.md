---
name: rdap-status-transfer-context
description: Read currently published domain lifecycle flags and explain which apply.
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

Read currently published domain lifecycle flags and explain which apply.

## Когда запускать

Scope the request to this question about a public subject. Read currently published domain lifecycle flags and explain which apply.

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

1. From authoritative RDAP, extract status strings and compare to their official EPP meanings.
2. Apply this acceptance test. Separate transfer prohibition from hold and deletion states, and preserve the time observed.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate transfer prohibition from hold and deletion states, and preserve the time observed. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare NS answers only if investigating whether a hold changed DNS visibility.

## Проверка совпадений

Separate transfer prohibition from hold and deletion states, and preserve the time observed.

## Ошибки и ограничения

A prohibition flag may be routine registrar protection.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["A prohibition flag may be routine registrar protection."]}
```
