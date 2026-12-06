---
name: evm-contract-creation-proof
description: Bind a contract to its public deployment transaction.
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

Bind a contract to its public deployment transaction.

## Когда запускать

Scope the request to this question about a public subject. Bind a contract to its public deployment transaction.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read explorer's creation transaction and inspect receipt or documented factory trace.
2. Apply this acceptance test. Match created contract address and distinguish direct from internal creation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match created contract address and distinguish direct from internal creation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check documented factory event for a deployment through a factory.

## Проверка совпадений

Match created contract address and distinguish direct from internal creation.

## Ошибки и ограничения

Direct to=null does not capture all creates.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}
```

```json
{"evidence": [], "limitations": ["Direct to=null does not capture all creates."]}
```
