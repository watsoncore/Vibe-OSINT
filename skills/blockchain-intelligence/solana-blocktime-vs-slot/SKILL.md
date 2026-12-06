---
name: solana-blocktime-vs-slot
description: Explain mismatched date precision between public Solana sources.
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

Explain mismatched date precision between public Solana sources.

## Когда запускать

Scope the request to this question about a public subject. Explain mismatched date precision between public Solana sources.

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

1. Use getBlockTime for exact slot, compare transaction.blockTime and block-height practice.
2. Apply this acceptance test. Use slot ordering when time is null or ties occur.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use slot ordering when time is null or ties occur. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify finalized parent block and transaction signature.

## Проверка совпадений

Use slot ordering when time is null or ties occur.

## Ошибки и ограничения

Skipped slots are not blocks.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta slot with its canonical block and one signature copied from its transactions"}
```

```json
{"evidence": [], "limitations": ["Skipped slots are not blocks."]}
```
