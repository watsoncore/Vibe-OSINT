---
name: evm-fee-components-reconcile
description: Recompute paid transaction fees from a public receipt.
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

Recompute paid transaction fees from a public receipt.

## Когда запускать

Scope the request to this question about a public subject. Recompute paid transaction fees from a public receipt.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Multiply gasUsed and effectiveGasPrice as exact integers.
2. Apply this acceptance test. Keep the published ceiling separate and account for documented L1 fees.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep the published ceiling separate and account for documented L1 fees. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the particular chain's fee documentation.

## Проверка совпадений

Keep the published ceiling separate and account for documented L1 fees.

## Ошибки и ограничения

Rollups can add fee components.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet block 20000000 and one transaction hash from its RPC transaction list"}
```

```json
{"evidence": [], "limitations": ["Rollups can add fee components."]}
```
