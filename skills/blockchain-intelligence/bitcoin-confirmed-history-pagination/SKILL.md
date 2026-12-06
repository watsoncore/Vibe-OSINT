---
name: bitcoin-confirmed-history-pagination
description: Verify distinct confirmed address history pages and their cursor chain.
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

Verify distinct confirmed address history pages and their cursor chain.

## Когда запускать

Scope the request to this question about a public subject. Verify distinct confirmed address history pages and their cursor chain.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Start with /address/{address}/txs/chain and follow the last seen txid according to Esplora docs.
2. Apply this acceptance test. Deduplicate exact txids and retain page boundaries and observation time.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Deduplicate exact txids and retain page boundaries and observation time. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare omitted mempool events using separate txs/mempool endpoint.

## Проверка совпадений

Deduplicate exact txids and retain page boundaries and observation time.

## Ошибки и ограничения

An address's first page can change as new blocks arrive.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"}
```

```json
{"evidence": [], "limitations": ["An address's first page can change as new blocks arrive."]}
```
