---
name: solana-inner-instruction-order
description: Find a public event's inner instruction and controlling program.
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

Find a public event's inner instruction and controlling program.

## Когда запускать

Scope the request to this question about a public subject. Find a public event's inner instruction and controlling program.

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

1. Read transaction meta.innerInstructions and outer instruction indexes.
2. Apply this acceptance test. Associate the nested instruction with the correct program and parent order.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Associate the nested instruction with the correct program and parent order. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify program attribution from official program docs or IDL where public.

## Проверка совпадений

Associate the nested instruction with the correct program and parent order.

## Ошибки и ограничения

CPI can trigger multiple internal actions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta slot with its canonical block and one signature copied from its transactions"}
```

```json
{"evidence": [], "limitations": ["CPI can trigger multiple internal actions."]}
```
