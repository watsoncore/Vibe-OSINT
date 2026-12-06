---
name: ct-time-vs-domain-history
description: Compare certificate issuance with an independently documented domain
  timeline.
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

Compare certificate issuance with an independently documented domain timeline.

## Когда запускать

Scope the request to this question about a public subject. Compare certificate issuance with an independently documented domain timeline.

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

1. Capture early exact-name CT issuance and registrar creation event, then normalize both to UTC.
2. Apply this acceptance test. Check whether earliest observed issuance predates current registration due to re-registration or history coverage.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check whether earliest observed issuance predates current registration due to re-registration or history coverage. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Inspect archived primary site material around the first certificate time.

## Проверка совпадений

Check whether earliest observed issuance predates current registration due to re-registration or history coverage.

## Ошибки и ограничения

CT first sighting bounds observation and may omit earlier deployments.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["CT first sighting bounds observation and may omit earlier deployments."]}
```
