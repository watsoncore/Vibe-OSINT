---
name: gansar-compare-balance-wei
description: Check whether Gansar and Blockscout observed the same integer wei balance
  for one Ethereum address.
version: 1.0.0
category: blockchain-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - vibe-gansar
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check whether Gansar and Blockscout observed the same integer wei balance for one Ethereum address.

## Когда запускать

Scope the request to this question about a public subject. Check whether Gansar and Blockscout observed the same integer wei balance for one Ethereum address.

## Входные данные

`subject` is a public wallet address, an explicitly scoped list of addresses, or a Gansar snapshot ID, as indicated in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`vibe-gansar`, `vibe-osint`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read the Gansar balances section for eth and locate the ethereum_rpc row with amount_wei. Run ethereum-address-state with the same hexadecimal address and read Blockscout’s coin_balance.
2. Apply this acceptance test. Compare both integer strings as exact wei. Preserve the two observation IDs and the explorer’s update block. Treat a missing integer or uncertain corresponding height as a limit on the inference.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare both integer strings as exact wei. Preserve the two observation IDs and the explorer’s update block. Treat a missing integer or uncertain corresponding height as a limit on the inference. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

To establish a discrepancy at one block, query canonical Ethereum state at the explorer’s update block and check the matching block reference.

## Проверка совпадений

Compare both integer strings as exact wei. Preserve the two observation IDs and the explorer’s update block. Treat a missing integer or uncertain corresponding height as a limit on the inference.

## Ошибки и ограничения

A latest RPC observation and an indexed balance may belong to different blocks. Float-derived values can hide low-order wei differences.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet public address 0x0000000000000000000000000000000000000000"}
```

```json
{"evidence": [], "limitations": ["A latest RPC observation and an indexed balance may belong to different blocks. Float-derived values can hide low-order wei differences."]}
```
