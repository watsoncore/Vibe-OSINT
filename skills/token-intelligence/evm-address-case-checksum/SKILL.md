---
name: evm-address-case-checksum
description: Confirm if presented EVM address spelling is equivalent.
version: 1.0.0
category: token-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - blockscout
  - ethereum-json-rpc
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Confirm if presented EVM address spelling is equivalent.

## Когда запускать

Scope the request to this question about a public subject. Confirm if presented EVM address spelling is equivalent.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Normalize exact bytes and test the published checksum convention separately.
2. Apply this acceptance test. Use chain-qualified bytes and preserve supplied spelling for comparison.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use chain-qualified bytes and preserve supplied spelling for comparison. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check authoritative record for both display forms.

## Проверка совпадений

Use chain-qualified bytes and preserve supplied spelling for comparison.

## Ошибки и ограничения

Some applications display lower-case addresses universally.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}
```

```json
{"evidence": [], "limitations": ["Some applications display lower-case addresses universally."]}
```
