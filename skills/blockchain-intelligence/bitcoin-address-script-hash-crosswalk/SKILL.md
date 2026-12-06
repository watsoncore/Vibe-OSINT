---
name: bitcoin-address-script-hash-crosswalk
description: Verify that a pubkey script and publicly recorded address correspond.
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

Verify that a pubkey script and publicly recorded address correspond.

## Когда запускать

Scope the request to this question about a public subject. Verify that a pubkey script and publicly recorded address correspond.

## Входные данные

`subject` is a public Bitcoin mainnet txid, address, block height or hash identified in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockstream-esplora`, `gansar`.

- [Primary documentation 1](https://github.com/Blockstream/esplora/blob/master/API.md)
- [Primary documentation 2](https://developer.bitcoin.org/reference/transactions.html)
- [Primary documentation 3](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Decode the public script using trusted Bitcoin tooling or data from its Esplora transaction output.
2. Apply this acceptance test. Confirm checksum and network and compare exact locking script bytes.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Confirm checksum and network and compare exact locking script bytes. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

If using Esplora scripthash, compute its documented hash order from the script.

## Проверка совпадений

Confirm checksum and network and compare exact locking script bytes.

## Ошибки и ограничения

The same address cannot represent every script form.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Bitcoin mainnet address 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"}
```

```json
{"evidence": [], "limitations": ["The same address cannot represent every script form."]}
```
