---
name: dns-null-mx-policy
description: Check whether a public domain explicitly signals that it accepts no mail.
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

Check whether a public domain explicitly signals that it accepts no mail.

## Когда запускать

Scope the request to this question about a public subject. Check whether a public domain explicitly signals that it accepts no mail.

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

1. Query DoH type=MX and parse preference and exchange. Distinguish an exchange consisting of a dot from an empty set.
2. Apply this acceptance test. Verify exactly one null MX with preference zero before recording the published mail policy.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify exactly one null MX with preference zero before recording the published mail policy. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read the domain's official contact page for an authorized communication path.

## Проверка совпадений

Verify exactly one null MX with preference zero before recording the published mail policy.

## Ошибки и ограничения

Absence of MX follows separate SMTP fallback rules and lacks explicit negative policy.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Absence of MX follows separate SMTP fallback rules and lacks explicit negative policy."]}
```
