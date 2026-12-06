---
name: ton-logical-time-chronology
description: Resolve equal wall-clock timestamps across TON account events.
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

Resolve equal wall-clock timestamps across TON account events.

## Когда запускать

Scope the request to this question about a public subject. Resolve equal wall-clock timestamps across TON account events.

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

1. Read logical time and hash of events for the same account in Gansar or TONAPI.
2. Apply this acceptance test. Order within that account by lt under the documented scope.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Order within that account by lt under the documented scope. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare linked message IDs for cross-account chronology.

## Проверка совпадений

Order within that account by lt under the documented scope.

## Ошибки и ограничения

lt is not an absolute public timestamp.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "One public TON mainnet contract from Tonviewer, its friendly address and a transaction from its timeline"}
```

```json
{"evidence": [], "limitations": ["lt is not an absolute public timestamp."]}
```
