---
name: evm-log-removed-observation
description: Handle a removed public log after a chain update.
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

Handle a removed public log after a chain update.

## Когда запускать

Scope the request to this question about a public subject. Handle a removed public log after a chain update.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Keep logIndex, blockHash and transactionHash; compare latest receipt and canonical block.
2. Apply this acceptance test. Distinguish duplicate observations from removed entries.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish duplicate observations from removed entries. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check at a later finalized block.

## Проверка совпадений

Distinguish duplicate observations from removed entries.

## Ошибки и ограничения

Some explorer indexes retain orphan records briefly.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet block 20000000 and its receipts or saved indexed block hashes"}
```

```json
{"evidence": [], "limitations": ["Some explorer indexes retain orphan records briefly."]}
```
