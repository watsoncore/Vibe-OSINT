---
name: evm-bridge-message-binding
description: Verify a claimed bridge relationship using a protocol message.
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

Verify a claimed bridge relationship using a protocol message.

## Когда запускать

Scope the request to this question about a public subject. Verify a claimed bridge relationship using a protocol message.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read protocol bridge endpoint and matching public transaction receipts.
2. Apply this acceptance test. Require protocol-defined message ID linkage and same chain pair.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require protocol-defined message ID linkage and same chain pair. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check destination claim or proof status from official explorer.

## Проверка совпадений

Require protocol-defined message ID linkage and same chain pair.

## Ошибки и ограничения

A routing service can split transfers.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An official bridge deposit transaction on Ethereum and its settlement receipt on the destination chain"}
```

```json
{"evidence": [], "limitations": ["A routing service can split transfers."]}
```
