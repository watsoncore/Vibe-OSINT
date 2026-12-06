---
name: bitcoin-tip-confirmation-count
description: Measure confirmations from a tx block height and observed current chain
  height.
version: 1.0.0
category: blockchain-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - blockstream-esplora
  - gansar
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Measure confirmations from a tx block height and observed current chain height.

## Когда запускать

Scope the request to this question about a public subject. Measure confirmations from a tx block height and observed current chain height.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read /tx/{txid}/status, confirm block status and read /blocks/tip/height in one observation window.
2. Apply this acceptance test. Compute tip minus block height plus one only for best-chain confirmed block.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compute tip minus block height plus one only for best-chain confirmed block. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Repeat after a known new block if status changed.

## Проверка совпадений

Compute tip minus block height plus one only for best-chain confirmed block.

## Ошибки и ограничения

Tip can change between API calls.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Bitcoin mainnet block height 840000 and the current tip returned by the same Esplora server"}
```

```json
{"evidence": [], "limitations": ["Tip can change between API calls."]}
```
