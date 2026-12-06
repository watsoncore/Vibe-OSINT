---
name: solana-rent-exemption-comparison
description: Check whether a publicly documented account balance estimate uses the
  correct rent parameters.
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

Check whether a publicly documented account balance estimate uses the correct rent parameters.

## Когда запускать

Scope the request to this question about a public subject. Check whether a publicly documented account balance estimate uses the correct rent parameters.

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

1. Read account data size and use getMinimumBalanceForRentExemption for that byte count.
2. Apply this acceptance test. Record slot/context and distinguish rent threshold from available funds.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record slot/context and distinguish rent threshold from available funds. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check account owner program rules for allocation.

## Проверка совпадений

Record slot/context and distinguish rent threshold from available funds.

## Ошибки и ограничения

Network parameters can change.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta account 11111111111111111111111111111111 and account data length"}
```

```json
{"evidence": [], "limitations": ["Network parameters can change."]}
```
