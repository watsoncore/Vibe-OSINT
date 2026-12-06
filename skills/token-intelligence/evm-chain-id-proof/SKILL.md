---
name: evm-chain-id-proof
description: Verify an RPC response belongs to the expected network.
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

Verify an RPC response belongs to the expected network.

## Когда запускать

Scope the request to this question about a public subject. Verify an RPC response belongs to the expected network.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Call eth_chainId and compare the hex result to the official chain registry.
2. Apply this acceptance test. Require numeric equality before accepting balances.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require numeric equality before accepting balances. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check an official known block hash.

## Проверка совпадений

Require numeric equality before accepting balances.

## Ошибки и ограничения

Address bytes can recur across chains.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet official JSON-RPC endpoint and its finalised block"}
```

```json
{"evidence": [], "limitations": ["Address bytes can recur across chains."]}
```
