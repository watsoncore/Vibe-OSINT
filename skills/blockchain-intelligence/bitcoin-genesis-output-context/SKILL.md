---
name: bitcoin-genesis-output-context
description: Explain why a genesis coinbase record differs from a normal spendable
  output.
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

Explain why a genesis coinbase record differs from a normal spendable output.

## Когда запускать

Scope the request to this question about a public subject. Explain why a genesis coinbase record differs from a normal spendable output.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Open block zero and its coinbase transaction in two public sources, compare consensus history with displayed address statistics.
2. Apply this acceptance test. Keep known original genesis output separate from later transactions to the same address.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep known original genesis output separate from later transactions to the same address. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Examine canonical outpoints of later donations independently.

## Проверка совпадений

Keep known original genesis output separate from later transactions to the same address.

## Ошибки и ограничения

A sum in an explorer may omit the historical genesis output from spendable funds.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Bitcoin mainnet block height 0, coinbase output index 0"}
```

```json
{"evidence": [], "limitations": ["A sum in an explorer may omit the historical genesis output from spendable funds."]}
```
