---
name: bitcoin-script-type-attribution
description: Identify the public locking script type of one transaction output.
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

Identify the public locking script type of one transaction output.

## Когда запускать

Scope the request to this question about a public subject. Identify the public locking script type of one transaction output.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read scriptpubkey_type, scriptpubkey and optional scriptpubkey_address from the exact selected vout.
2. Apply this acceptance test. Match output index and network; do not infer owner from format or script type.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match output index and network; do not infer owner from format or script type. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the spending inputs for public script context if confirmed.

## Проверка совпадений

Match output index and network; do not infer owner from format or script type.

## Ошибки и ограничения

Some scripts have no conventional address representation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"}
```

```json
{"evidence": [], "limitations": ["Some scripts have no conventional address representation."]}
```
