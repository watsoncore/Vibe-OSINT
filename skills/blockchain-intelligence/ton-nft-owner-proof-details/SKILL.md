---
name: ton-nft-owner-proof-details
description: Check whether a reported TON NFT owner is supported by on-chain evidence.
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

Check whether a reported TON NFT owner is supported by on-chain evidence.

## Когда запускать

Scope the request to this question about a public subject. Check whether a reported TON NFT owner is supported by on-chain evidence.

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

1. Call gansar_investigate_ton_nft for the exact public NFT item and inspect verified record and transactions.
2. Apply this acceptance test. Require documented item status plus owner proof; distinguish escrow.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require documented item status plus owner proof; distinguish escrow. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check exact contract get_nft_data using official explorer UI.

## Проверка совпадений

Require documented item status plus owner proof; distinguish escrow.

## Ошибки и ограничения

Public listings alone describe a sale offer.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "foundation.ton and the TON mainnet NFT item that the resolver returns"}
```

```json
{"evidence": [], "limitations": ["Public listings alone describe a sale offer."]}
```
