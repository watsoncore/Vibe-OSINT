---
name: dns-ptr-forward-confirmation
description: Check forward-confirmed reverse DNS for one public endpoint.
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

Check forward-confirmed reverse DNS for one public endpoint.

## Когда запускать

Scope the request to this question about a public subject. Check forward-confirmed reverse DNS for one public endpoint.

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

1. Open its published PTR via reverse address notation, then resolve the exact PTR name to A or AAAA as appropriate.
2. Apply this acceptance test. Require the original IP in the forward set for a forward-confirmed result.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require the original IP in the forward set for a forward-confirmed result. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the name with the registry or public service documentation when attributing a service.

## Проверка совпадений

Require the original IP in the forward set for a forward-confirmed result.

## Ошибки и ограничения

Shared PTR or IP can bind infrastructure across different tenants.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1.1.1.1"}
```

```json
{"evidence": [], "limitations": ["Shared PTR or IP can bind infrastructure across different tenants."]}
```
