---
name: ton-bounce-vs-executed-transfer
description: Distinguish a bounced TON message from a completed received transfer.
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

Distinguish a bounced TON message from a completed received transfer.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a bounced TON message from a completed received transfer.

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

1. Compare transaction message chain, bounce flags, execution phases and public event status.
2. Apply this acceptance test. Require actual credited state or confirmed event rather than intended message body.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require actual credited state or confirmed event rather than intended message body. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check outgoing bounce or fee burn effects if relevant.

## Проверка совпадений

Require actual credited state or confirmed event rather than intended message body.

## Ошибки и ограничения

Indexer labels can conflate attempted and executed operations.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "One public TON mainnet contract from Tonviewer, its friendly address and a transaction from its timeline"}
```

```json
{"evidence": [], "limitations": ["Indexer labels can conflate attempted and executed operations."]}
```
