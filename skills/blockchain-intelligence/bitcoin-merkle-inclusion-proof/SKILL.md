---
name: bitcoin-merkle-inclusion-proof
description: Validate a transaction's inclusion from an Esplora Merkle proof and header.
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

Validate a transaction's inclusion from an Esplora Merkle proof and header.

## Когда запускать

Scope the request to this question about a public subject. Validate a transaction's inclusion from an Esplora Merkle proof and header.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read /tx/{txid}/merkle-proof and block header; recompute the Merkle root from branch, position and parsed hash byte order.
2. Apply this acceptance test. Require equality to the root in the matching header and document chain-status scope.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require equality to the root in the matching header and document chain-status scope. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the known block hash with another public node or archive.

## Проверка совпадений

Require equality to the root in the matching header and document chain-status scope.

## Ошибки и ограничения

A correct branch can prove inclusion in a block outside the current best chain.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Bitcoin mainnet block height 840000 and a txid from its decoded transaction list"}
```

```json
{"evidence": [], "limitations": ["A correct branch can prove inclusion in a block outside the current best chain."]}
```
