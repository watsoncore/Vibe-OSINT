---
name: bitcoin-utxo-current-state
description: Check an exact public address's currently indexed unspent outpoints.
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

Check an exact public address's currently indexed unspent outpoints.

## Когда запускать

Scope the request to this question about a public subject. Check an exact public address's currently indexed unspent outpoints.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read /address/{address}/utxo, compare txid/vout values and group confirmed versus unconfirmed entries.
2. Apply this acceptance test. Compare any cited outpoint to its outspend record. Report observation time.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare any cited outpoint to its outspend record. Report observation time. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify original output's locking script and nominal BTC value.

## Проверка совпадений

Compare any cited outpoint to its outspend record. Report observation time.

## Ошибки и ограничения

Indexer lag and mempool variants can cause transient differences.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"}
```

```json
{"evidence": [], "limitations": ["Indexer lag and mempool variants can cause transient differences."]}
```
