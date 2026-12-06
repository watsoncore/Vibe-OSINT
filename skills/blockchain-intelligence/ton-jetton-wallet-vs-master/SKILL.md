---
name: ton-jetton-wallet-vs-master
description: Compare a public TON jetton wallet and its master contract.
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

Compare a public TON jetton wallet and its master contract.

## Когда запускать

Scope the request to this question about a public subject. Compare a public TON jetton wallet and its master contract.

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

1. Open the published jetton wallet state, extract owner and jetton master in the explorer.
2. Apply this acceptance test. Use chain-address and token-master roles explicitly, keep each field's proof.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use chain-address and token-master roles explicitly, keep each field's proof. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow the master contract to check decimals and token identity.

## Проверка совпадений

Use chain-address and token-master roles explicitly, keep each field's proof.

## Ошибки и ограничения

Wallet contract addresses vary per owner and master.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "TON mainnet jetton wallet and the master address returned by get_wallet_data"}
```

```json
{"evidence": [], "limitations": ["Wallet contract addresses vary per owner and master."]}
```
