---
name: evm-log-order-within-block
description: Reconstruct the order of public events in one block.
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

Reconstruct the order of public events in one block.

## Когда запускать

Scope the request to this question about a public subject. Reconstruct the order of public events in one block.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read blockHash, transactionIndex and logIndex from both receipts.
2. Apply this acceptance test. Use index ordering only after verifying canonical membership.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use index ordering only after verifying canonical membership. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check another event index for omissions.

## Проверка совпадений

Use index ordering only after verifying canonical membership.

## Ошибки и ограничения

Timestamp is shared by many records.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet block 20000000 and its receipts or saved indexed block hashes"}
```

```json
{"evidence": [], "limitations": ["Timestamp is shared by many records."]}
```
