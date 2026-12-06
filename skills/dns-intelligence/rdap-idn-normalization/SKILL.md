---
name: rdap-idn-normalization
description: Check that a claimed Unicode domain matches its registered ASCII form.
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

Check that a claimed Unicode domain matches its registered ASCII form.

## Когда запускать

Scope the request to this question about a public subject. Check that a claimed Unicode domain matches its registered ASCII form.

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

1. Apply IDNA to the supplied name and compare the A-label to ldhName and unicodeName returned by authoritative RDAP.
2. Apply this acceptance test. Treat mixed scripts and confusable labels as candidates for manual inspection, not as identical domains.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat mixed scripts and confusable labels as candidates for manual inspection, not as identical domains. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check exact URLs and public business references before linking to a project.

## Проверка совпадений

Treat mixed scripts and confusable labels as candidates for manual inspection, not as identical domains.

## Ошибки и ограничения

A visually similar display name may resolve to unrelated ASCII labels.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["A visually similar display name may resolve to unrelated ASCII labels."]}
```
