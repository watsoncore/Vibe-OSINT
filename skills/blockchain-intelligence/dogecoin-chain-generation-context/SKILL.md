---
name: dogecoin-chain-generation-context
description: Distinguish Dogecoin coinbase rewards from ordinary public transfers.
version: 1.0.0
category: blockchain-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - gansar
  - solana-rpc
  - tonapi
  - tronscan
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Distinguish Dogecoin coinbase rewards from ordinary public transfers.

## Когда запускать

Scope the request to this question about a public subject. Distinguish Dogecoin coinbase rewards from ordinary public transfers.

## Входные данные

`subject` is a public address, event ID or asset identifier on the specific documented chain. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gansar`, `solana-rpc`, `tonapi`, `tronscan`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)
- [Primary documentation 2](https://solana.com/docs/rpc)
- [Primary documentation 3](https://docs.ton.org/)
- [Primary documentation 4](https://developers.tron.network/)
- [Primary documentation 5](https://github.com/Blockstream/esplora/blob/master/API.md)

## Порядок исследования

1. Inspect first transaction of the exact block and validate coinbase structure using public block data.
2. Apply this acceptance test. Record block height, hash and native reward units separately from transaction fees.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record block height, hash and native reward units separately from transaction fees. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check current canonical best chain for that block.

## Проверка совпадений

Record block height, hash and native reward units separately from transaction fees.

## Ошибки и ограничения

Explorer coverage can differ on early historical blocks.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Dogecoin mainnet genesis block and the corresponding public source release"}
```

```json
{"evidence": [], "limitations": ["Explorer coverage can differ on early historical blocks."]}
```
