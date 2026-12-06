---
name: tron-trc20-amount-scaling
description: Verify a TRC-20 display amount using contract metadata and event integer.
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

Verify a TRC-20 display amount using contract metadata and event integer.

## Когда запускать

Scope the request to this question about a public subject. Verify a TRC-20 display amount using contract metadata and event integer.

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

1. Read exact contract, topics/data and token decimals from official public sources.
2. Apply this acceptance test. Preserve TRON chain, contract and integer amount before scaling.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Preserve TRON chain, contract and integer amount before scaling. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check transfer projection in a second explorer.

## Проверка совпадений

Preserve TRON chain, contract and integer amount before scaling.

## Ошибки и ограничения

Some duplicated symbols identify unrelated contracts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tron mainnet USDT at TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t and a successful transfer receipt"}
```

```json
{"evidence": [], "limitations": ["Some duplicated symbols identify unrelated contracts."]}
```
