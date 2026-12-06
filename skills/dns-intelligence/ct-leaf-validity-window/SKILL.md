---
name: ct-leaf-validity-window
description: Check certificate history for one exact public hostname without enumerating
  sibling hosts.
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

Check certificate history for one exact public hostname without enumerating sibling hosts.

## Когда запускать

Scope the request to this question about a public subject. Check certificate history for one exact public hostname without enumerating sibling hosts.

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

1. Read Cert Spotter issuances for the exact hostname, project not_before/not_after and dns_names, and retain the issuance ID.
2. Apply this acceptance test. Accept only exact SAN or a matching single-label wildcard; validate the wildcard scope explicitly.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Accept only exact SAN or a matching single-label wildcard; validate the wildcard scope explicitly. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Look up certificate fingerprint or CT log proof if the observation matters.

## Проверка совпадений

Accept only exact SAN or a matching single-label wildcard; validate the wildcard scope explicitly.

## Ошибки и ограничения

CT records issuance, not active deployment.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["CT records issuance, not active deployment."]}
```
