---
name: bitcoin-address-summary-reconcile
description: Reconcile observed Bitcoin address balance from Esplora's funded and
  spent counters.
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

Reconcile observed Bitcoin address balance from Esplora's funded and spent counters.

## Когда запускать

Scope the request to this question about a public subject. Reconcile observed Bitcoin address balance from Esplora's funded and spent counters.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read /address/{address}; subtract spent_txo_sum from funded_txo_sum for chain_stats and mempool_stats independently.
2. Apply this acceptance test. Keep sats as integers and clearly label whether mempool adjustments are included.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep sats as integers and clearly label whether mempool adjustments are included. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the current UTXO list for a possible indexing discrepancy.

## Проверка совпадений

Keep sats as integers and clearly label whether mempool adjustments are included.

## Ошибки и ограничения

The displayed address balances from two explorers can cover different confirmation windows.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"}
```

```json
{"evidence": [], "limitations": ["The displayed address balances from two explorers can cover different confirmation windows."]}
```
