---
name: dns-caa-issuance-policy
description: Verify the effective public CAA policy of a domain.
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

Verify the effective public CAA policy of a domain.

## Когда запускать

Scope the request to this question about a public subject. Verify the effective public CAA policy of a domain.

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

1. Query CAA at the exact name, then walk to the first ancestor with a policy when required. Interpret issue and issuewild distinctly.
2. Apply this acceptance test. Keep flags and tag values verbatim and determine the scope of any mandatory unknown property.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep flags and tag values verbatim and determine the scope of any mandatory unknown property. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare candidate CA with a certificate-transparency observation after checking issuance time.

## Проверка совпадений

Keep flags and tag values verbatim and determine the scope of any mandatory unknown property.

## Ошибки и ограничения

CAA is checked at issuance and an old certificate can reflect a prior policy.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "example.com"}
```

```json
{"evidence": [], "limitations": ["CAA is checked at issuance and an old certificate can reflect a prior policy."]}
```
