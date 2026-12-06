---
name: evm-proxy-upgrade-event-check
description: Confirm a public upgrade announced by the protocol.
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

Confirm a public upgrade announced by the protocol.

## Когда запускать

Scope the request to this question about a public subject. Confirm a public upgrade announced by the protocol.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read relevant proxy event receipt using its published ABI.
2. Apply this acceptance test. Match new implementation, proxy address and log index.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match new implementation, proxy address and log index. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare implementation slot before and after the documented event.

## Проверка совпадений

Match new implementation, proxy address and log index.

## Ошибки и ограничения

An emitted event alone can be misleading on custom code.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet USDC 0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48 and a specific block"}
```

```json
{"evidence": [], "limitations": ["An emitted event alone can be misleading on custom code."]}
```
