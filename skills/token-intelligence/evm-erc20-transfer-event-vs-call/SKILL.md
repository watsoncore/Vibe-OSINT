---
name: evm-erc20-transfer-event-vs-call
description: Distinguish an attempted transfer call from an observed event.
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

Distinguish an attempted transfer call from an observed event.

## Когда запускать

Scope the request to this question about a public subject. Distinguish an attempted transfer call from an observed event.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Check transaction status and inspect Transfer logs by contract and log index.
2. Apply this acceptance test. Record emitted events only under the verified receipt context.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record emitted events only under the verified receipt context. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the explorer token-transfer projection.

## Проверка совпадений

Record emitted events only under the verified receipt context.

## Ошибки и ограничения

Routers can emit several token transfers.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet block 20000000 and one transaction hash from its RPC transaction list"}
```

```json
{"evidence": [], "limitations": ["Routers can emit several token transfers."]}
```
