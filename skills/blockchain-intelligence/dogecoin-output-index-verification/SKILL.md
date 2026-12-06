---
name: dogecoin-output-index-verification
description: Verify a Dogecoin output referenced in a public dataset.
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

Verify a Dogecoin output referenced in a public dataset.

## Когда запускать

Scope the request to this question about a public subject. Verify a Dogecoin output referenced in a public dataset.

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

1. Open exact txid and output index in a documented Dogecoin explorer and compare value and locking script.
2. Apply this acceptance test. Require chain ID and direct output index; keep satoshi-like units confirmed by source.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require chain ID and direct output index; keep satoshi-like units confirmed by source. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check outspend or original receipt in a second explorer.

## Проверка совпадений

Require chain ID and direct output index; keep satoshi-like units confirmed by source.

## Ошибки и ограничения

Bitcoin and Dogecoin share some structural fields.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Dogecoin mainnet transaction copied from a mined block and a specific output index"}
```

```json
{"evidence": [], "limitations": ["Bitcoin and Dogecoin share some structural fields."]}
```
