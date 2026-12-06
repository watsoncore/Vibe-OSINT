---
name: bitcoin-output-spend-provenance
description: Verify whether a specified transaction output was spent.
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

Verify whether a specified transaction output was spent.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a specified transaction output was spent.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read /tx/{txid}/outspend/{vout} from Esplora, then open the returned spending txid and its exact input.
2. Apply this acceptance test. Require exact recorded outpoint instead of linking by amount or address alone.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require exact recorded outpoint instead of linking by amount or address alone. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify the spending transaction's confirmation and canonical block.

## Проверка совпадений

Require exact recorded outpoint instead of linking by amount or address alone.

## Ошибки и ограничения

A mempool spend may be replaced or dropped.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"}
```

```json
{"evidence": [], "limitations": ["A mempool spend may be replaced or dropped."]}
```
