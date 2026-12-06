---
name: tron-transaction-return-status
description: Verify success of a supplied public Tron transaction.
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

Verify success of a supplied public Tron transaction.

## Когда запускать

Scope the request to this question about a public subject. Verify success of a supplied public Tron transaction.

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

1. Use documented TronGrid or TronScan transaction info and match txID and receipt result.
2. Apply this acceptance test. Separate included block from successful execution.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate included block from successful execution. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check TRC event array and exact log index if interpreting transfers.

## Проверка совпадений

Separate included block from successful execution.

## Ошибки и ограничения

Inclusion can coexist with a failed contract action.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public Tron mainnet transaction hash and its receipt copied from Tronscan"}
```

```json
{"evidence": [], "limitations": ["Inclusion can coexist with a failed contract action."]}
```
