---
name: evm-erc721-token-id-identity
description: Verify one NFT identity by complete chain-qualified key.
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

Verify one NFT identity by complete chain-qualified key.

## Когда запускать

Scope the request to this question about a public subject. Verify one NFT identity by complete chain-qualified key.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Check exact contract, network and token ID in the public NFT record.
2. Apply this acceptance test. Keep mutable metadata URI separate from on-chain identity.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep mutable metadata URI separate from on-chain identity. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Verify public owner at the relevant block if available.

## Проверка совпадений

Keep mutable metadata URI separate from on-chain identity.

## Ошибки и ограничения

Different collections routinely reuse token IDs.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet 0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D and token ID 1"}
```

```json
{"evidence": [], "limitations": ["Different collections routinely reuse token IDs."]}
```
