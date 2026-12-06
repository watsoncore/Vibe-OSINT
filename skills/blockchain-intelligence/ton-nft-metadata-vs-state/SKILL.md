---
name: ton-nft-metadata-vs-state
description: Verify whether a TON NFT assertion comes from on-chain state or off-chain
  metadata.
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

Verify whether a TON NFT assertion comes from on-chain state or off-chain metadata.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a TON NFT assertion comes from on-chain state or off-chain metadata.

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

1. Compare verified address/item record with exact metadata URI and the original source's fields.
2. Apply this acceptance test. Do not infer ownership or authenticity from display title and image.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Do not infer ownership or authenticity from display title and image. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check linked collection contract and vendor provenance.

## Проверка совпадений

Do not infer ownership or authenticity from display title and image.

## Ошибки и ограничения

Metadata URI content may change.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "foundation.ton and the TON mainnet NFT item that the resolver returns"}
```

```json
{"evidence": [], "limitations": ["Metadata URI content may change."]}
```
