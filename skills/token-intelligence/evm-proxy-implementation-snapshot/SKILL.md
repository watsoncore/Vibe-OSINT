---
name: evm-proxy-implementation-snapshot
description: Identify a public proxy's implementation at one block.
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

Identify a public proxy's implementation at one block.

## Когда запускать

Scope the request to this question about a public subject. Identify a public proxy's implementation at one block.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Compare explorer proxy metadata with documented EIP-1967 slot at the same block.
2. Apply this acceptance test. Keep proxy and implementation as separate addresses.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep proxy and implementation as separate addresses. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read project upgrade notices for alternate implementations.

## Проверка совпадений

Keep proxy and implementation as separate addresses.

## Ошибки и ограничения

Custom proxy types can use different slots.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet USDC 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48 and a specific block"}
```

```json
{"evidence": [], "limitations": ["Custom proxy types can use different slots."]}
```
