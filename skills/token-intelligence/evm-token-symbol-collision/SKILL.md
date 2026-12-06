---
name: evm-token-symbol-collision
description: Identify different contracts that share a token symbol.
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

Identify different contracts that share a token symbol.

## Когда запускать

Scope the request to this question about a public subject. Identify different contracts that share a token symbol.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Compare contract/network with the issuer's published contract registry.
2. Apply this acceptance test. Record each token separately; symbol is just a display field.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record each token separately; symbol is just a display field. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify wrapped asset mappings with official bridge docs.

## Проверка совпадений

Record each token separately; symbol is just a display field.

## Ошибки и ограничения

Asset names can be self-asserted.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet WETH at 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2 and a second result advertising WETH"}
```

```json
{"evidence": [], "limitations": ["Asset names can be self-asserted."]}
```
