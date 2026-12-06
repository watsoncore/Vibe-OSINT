---
name: ton-raw-friendly-address-equivalence
description: Verify whether raw and friendly TON spellings identify the same account.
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

Verify whether raw and friendly TON spellings identify the same account.

## Когда запускать

Scope the request to this question about a public subject. Verify whether raw and friendly TON spellings identify the same account.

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

1. Use Gansar address normalization or official TON format decoder and compare workchain and account hash.
2. Apply this acceptance test. Record bounceable and test-only flags separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record bounceable and test-only flags separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check canonical address on the same mainnet explorer.

## Проверка совпадений

Record bounceable and test-only flags separately.

## Ошибки и ограничения

Friendly flags can describe message handling without changing identity.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "One public TON mainnet contract from Tonviewer, its friendly address and a transaction from its timeline"}
```

```json
{"evidence": [], "limitations": ["Friendly flags can describe message handling without changing identity."]}
```
