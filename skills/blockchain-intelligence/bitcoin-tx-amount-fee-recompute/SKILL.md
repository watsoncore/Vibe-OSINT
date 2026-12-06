---
name: bitcoin-tx-amount-fee-recompute
description: Cross-check the fee of a non-coinbase transaction using public inputs
  and outputs.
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

Cross-check the fee of a non-coinbase transaction using public inputs and outputs.

## Когда запускать

Scope the request to this question about a public subject. Cross-check the fee of a non-coinbase transaction using public inputs and outputs.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read /tx/{txid}, sum prevout.value and vout.value as integers in satoshis and subtract.
2. Apply this acceptance test. Require a complete prevout set and consistent units; compare to the API fee field.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require a complete prevout set and consistent units; compare to the API fee field. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Divide by documented virtual size for a fee-rate calculation, using the transaction's reported weight.

## Проверка совпадений

Require a complete prevout set and consistent units; compare to the API fee field.

## Ошибки и ограничения

Missing indexed prevouts prevent an exact total.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"}
```

```json
{"evidence": [], "limitations": ["Missing indexed prevouts prevent an exact total."]}
```
