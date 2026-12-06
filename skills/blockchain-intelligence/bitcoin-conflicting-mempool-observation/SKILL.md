---
name: bitcoin-conflicting-mempool-observation
description: Investigate whether two public mempool records attempt to spend the same
  known outpoint.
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

Investigate whether two public mempool records attempt to spend the same known outpoint.

## Когда запускать

Scope the request to this question about a public subject. Investigate whether two public mempool records attempt to spend the same known outpoint.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Compare exact vin txid/vout indexes from two supplied public txids and document time of each observation.
2. Apply this acceptance test. Require matching outpoint and observable state rather than a shared sender text.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require matching outpoint and observable state rather than a shared sender text. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check latest canonical block inclusion for both txids.

## Проверка совпадений

Require matching outpoint and observable state rather than a shared sender text.

## Ошибки и ограничения

A replacement can make the earlier version disappear from an index.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Two saved mempool records spending the same Bitcoin txid and output index"}
```

```json
{"evidence": [], "limitations": ["A replacement can make the earlier version disappear from an index."]}
```
