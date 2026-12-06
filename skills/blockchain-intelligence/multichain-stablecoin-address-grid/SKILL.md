---
name: multichain-stablecoin-address-grid
description: Compare an issuer's documented token contracts on several chains without
  joining by symbol.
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

Compare an issuer's documented token contracts on several chains without joining by symbol.

## Когда запускать

Scope the request to this question about a public subject. Compare an issuer's documented token contracts on several chains without joining by symbol.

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

1. Read official issuer address registry and match each public explorer entry by chain ID and contract.
2. Apply this acceptance test. Build separate node per chain/contract pair, verify wrapped protocol origin independently.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Build separate node per chain/contract pair, verify wrapped protocol origin independently. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare issuer announcements for migrations or deprecations.

## Проверка совпадений

Build separate node per chain/contract pair, verify wrapped protocol origin independently.

## Ошибки и ограничения

Symbols and logos can be copied by unrelated contracts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "USDC entries for Ethereum and Solana from the issuer's published contract registry"}
```

```json
{"evidence": [], "limitations": ["Symbols and logos can be copied by unrelated contracts."]}
```
