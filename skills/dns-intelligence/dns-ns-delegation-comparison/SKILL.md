---
name: dns-ns-delegation-comparison
description: Check that parent delegation and zone NS records agree.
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

Check that parent delegation and zone NS records agree.

## Когда запускать

Scope the request to this question about a public subject. Check that parent delegation and zone NS records agree.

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

1. Use dig +trace NS example.com or public DNS tools to compare the parent referral with zone NS answers.
2. Apply this acceptance test. Normalize trailing dots and compare exact fully qualified hostnames; record the source perspective.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Normalize trailing dots and compare exact fully qualified hostnames; record the source perspective. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check glue addresses for in-bailiwick servers only if the question concerns delegation health.

## Проверка совпадений

Normalize trailing dots and compare exact fully qualified hostnames; record the source perspective.

## Ошибки и ограничения

Parent and child can disagree temporarily when nameserver changes propagate.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["Parent and child can disagree temporarily when nameserver changes propagate."]}
```
