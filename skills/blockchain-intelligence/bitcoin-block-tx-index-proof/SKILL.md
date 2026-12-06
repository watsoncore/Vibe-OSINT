---
name: bitcoin-block-tx-index-proof
description: Check the transaction ID at a published block position.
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

Check the transaction ID at a published block position.

## Когда запускать

Scope the request to this question about a public subject. Check the transaction ID at a published block position.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Resolve block by hash, use /block/{hash}/txid/{index} and compare to /tx/{txid}/status.
2. Apply this acceptance test. Record zero-based index and exact block hash; confirm pagination or index convention.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record zero-based index and exact block hash; confirm pagination or index convention. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify coinbase when index equals zero.

## Проверка совпадений

Record zero-based index and exact block hash; confirm pagination or index convention.

## Ошибки и ограничения

A block height alone does not freeze its transaction ordering.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Bitcoin mainnet block height 840000 and its transaction at index 0"}
```

```json
{"evidence": [], "limitations": ["A block height alone does not freeze its transaction ordering."]}
```
