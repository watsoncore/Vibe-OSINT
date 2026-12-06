---
name: evm-log-topic-type-check
description: Validate the type of an emitted receipt event.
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

Validate the type of an emitted receipt event.

## Когда запускать

Scope the request to this question about a public subject. Validate the type of an emitted receipt event.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Compare the exact log topics with the signature hash from verified ABI.
2. Apply this acceptance test. Require emitting address and log index to match.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require emitting address and log index to match. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare official protocol event semantics.

## Проверка совпадений

Require emitting address and log index to match.

## Ошибки и ограничения

Matching topics do not establish publisher identity.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet block 20000000 and its receipts or saved indexed block hashes"}
```

```json
{"evidence": [], "limitations": ["Matching topics do not establish publisher identity."]}
```
