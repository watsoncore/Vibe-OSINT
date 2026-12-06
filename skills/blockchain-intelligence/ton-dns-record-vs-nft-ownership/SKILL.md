---
name: ton-dns-record-vs-nft-ownership
description: Distinguish a TON domain resolver record from ownership of the NFT item.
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

Distinguish a TON domain resolver record from ownership of the NFT item.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a TON domain resolver record from ownership of the NFT item.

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

1. Read documented TON DNS resolver and exact NFT item ownership separately.
2. Apply this acceptance test. Use owner and target wallet as separate graph relations and cite both timestamps.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use owner and target wallet as separate graph relations and cite both timestamps. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check whether the domain is expired or auctioned.

## Проверка совпадений

Use owner and target wallet as separate graph relations and cite both timestamps.

## Ошибки и ограничения

Resolution can point to an address other than the owner.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "foundation.ton and the TON mainnet NFT item that the resolver returns"}
```

```json
{"evidence": [], "limitations": ["Resolution can point to an address other than the owner."]}
```
