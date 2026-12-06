---
name: solana-token-pre-post-delta
description: Recompute token changes between indexed pre/post balances.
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

Recompute token changes between indexed pre/post balances.

## Когда запускать

Scope the request to this question about a public subject. Recompute token changes between indexed pre/post balances.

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

1. Compare meta.preTokenBalances and postTokenBalances using mint and accountIndex, preserving raw amounts and decimal scale.
2. Apply this acceptance test. Require same exact mint and compatible owner/program scope.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require same exact mint and compatible owner/program scope. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read token account record if authority context matters.

## Проверка совпадений

Require same exact mint and compatible owner/program scope.

## Ошибки и ограничения

Closed accounts may appear on only one side.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta slot with its canonical block and one signature copied from its transactions"}
```

```json
{"evidence": [], "limitations": ["Closed accounts may appear on only one side."]}
```
