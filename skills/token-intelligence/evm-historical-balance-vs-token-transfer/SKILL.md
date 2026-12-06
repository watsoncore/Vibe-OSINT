---
name: evm-historical-balance-vs-token-transfer
description: Check why a balance snapshot differs from a transfer record.
version: 1.0.0
category: token-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - curl
  - blockscout
  - ethereum-json-rpc
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check why a balance snapshot differs from a transfer record.

## Когда запускать

Scope the request to this question about a public subject. Check why a balance snapshot differs from a transfer record.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read exact token balance at a stated block and compare receipt value independently.
2. Apply this acceptance test. Verify chain, token contract, address and block separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify chain, token contract, address and block separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Review rebasing semantics or other events in the window.

## Проверка совпадений

Verify chain, token contract, address and block separately.

## Ошибки и ограничения

Some supply changes have no transfer event.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet 0x0000000000000000000000000000000000000000 at block 20000000"}
```

```json
{"evidence": [], "limitations": ["Some supply changes have no transfer event."]}
```
