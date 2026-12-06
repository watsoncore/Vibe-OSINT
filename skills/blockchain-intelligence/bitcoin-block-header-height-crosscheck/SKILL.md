---
name: bitcoin-block-header-height-crosscheck
description: Bind a transaction's reported block to the canonical header hash.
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

Bind a transaction's reported block to the canonical header hash.

## Когда запускать

Scope the request to this question about a public subject. Bind a transaction's reported block to the canonical header hash.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Fetch Esplora /block-height/{height}, then /block/{hash}/header and record height/hash pair.
2. Apply this acceptance test. Compare transaction status block hash and height with the independently resolved header.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare transaction status block hash and height with the independently resolved header. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review common chain tip when observing a potential reorganization.

## Проверка совпадений

Compare transaction status block hash and height with the independently resolved header.

## Ошибки и ограничения

A height can point to a different block after a reorg.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Bitcoin mainnet block height 840000"}
```

```json
{"evidence": [], "limitations": ["A height can point to a different block after a reorg."]}
```
