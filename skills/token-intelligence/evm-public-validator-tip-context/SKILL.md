---
name: evm-public-validator-tip-context
description: Separate block fee-recipient field from owner attribution.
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

Separate block fee-recipient field from owner attribution.

## Когда запускать

Scope the request to this question about a public subject. Separate block fee-recipient field from owner attribution.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read block miner or feeRecipient and check only explicit public service labels.
2. Apply this acceptance test. Preserve block height and field semantics with the attribution source.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Preserve block height and field semantics with the attribution source. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review validator or builder documentation for allocation terms.

## Проверка совпадений

Preserve block height and field semantics with the attribution source.

## Ошибки и ограничения

Recipient can be a service address instead of a person.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet official JSON-RPC endpoint and its finalised block"}
```

```json
{"evidence": [], "limitations": ["Recipient can be a service address instead of a person."]}
```
