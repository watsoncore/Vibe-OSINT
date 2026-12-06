---
name: evm-erc1155-batch-amounts
description: Separate per-token amounts in a TransferBatch event.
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

Separate per-token amounts in a TransferBatch event.

## Когда запускать

Scope the request to this question about a public subject. Separate per-token amounts in a TransferBatch event.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Decode ids and values arrays against the published ABI.
2. Apply this acceptance test. Require equal array lengths and preserve position pairing.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require equal array lengths and preserve position pairing. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare token-specific records in the official explorer.

## Проверка совпадений

Require equal array lengths and preserve position pairing.

## Ошибки и ограничения

A transaction can emit repeated IDs.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet ERC-1155 transaction receipt with a TransferBatch event and its emitting contract"}
```

```json
{"evidence": [], "limitations": ["A transaction can emit repeated IDs."]}
```
