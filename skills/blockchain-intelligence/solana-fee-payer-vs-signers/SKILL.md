---
name: solana-fee-payer-vs-signers
description: Identify the public fee payer separately from other signers.
version: 1.0.0
category: blockchain-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - gansar
  - solana-rpc
  - tonapi
  - tronscan
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Identify the public fee payer separately from other signers.

## Когда запускать

Scope the request to this question about a public subject. Identify the public fee payer separately from other signers.

## Входные данные

`subject` is a public address, event ID or asset identifier on the specific documented chain. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gansar`, `solana-rpc`, `tonapi`, `tronscan`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)
- [Primary documentation 2](https://solana.com/docs/rpc)
- [Primary documentation 3](https://docs.ton.org/)
- [Primary documentation 4](https://developers.tron.network/)
- [Primary documentation 5](https://github.com/Blockstream/esplora/blob/master/API.md)

## Порядок исследования

1. Inspect account keys, signer flags and message ordering in public transaction.
2. Apply this acceptance test. Verify fee payer role against transaction format and fee charge metadata.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify fee payer role against transaction format and fee charge metadata. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare program authority and signed accounts as separate facts.

## Проверка совпадений

Verify fee payer role against transaction format and fee charge metadata.

## Ошибки и ограничения

A co-signer need not pay the fee.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta slot with its canonical block and one signature copied from its transactions"}
```

```json
{"evidence": [], "limitations": ["A co-signer need not pay the fee."]}
```
