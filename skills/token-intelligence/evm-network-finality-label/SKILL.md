---
name: evm-network-finality-label
description: Check whether observed inclusion is safe or finalized.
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

Check whether observed inclusion is safe or finalized.

## Когда запускать

Scope the request to this question about a public subject. Check whether observed inclusion is safe or finalized.

## Входные данные

`subject` is a public EVM chain-qualified address, block or transaction hash. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`curl`, `blockscout`, `ethereum-json-rpc`.

- [Primary documentation 1](https://ethereum.org/en/developers/docs/apis/json-rpc/)
- [Primary documentation 2](https://docs.blockscout.com/api-reference/get-transaction-info)
- [Primary documentation 3](https://docs.blockscout.com/api-reference/get-token-info)
- [Primary documentation 4](https://eips.ethereum.org/)

## Порядок исследования

1. Read documented safe/finalized tags for the network and compare transaction block hash.
2. Apply this acceptance test. Verify the network's finality definition before drawing a conclusion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Verify the network's finality definition before drawing a conclusion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check rollup settlement evidence if relevant.

## Проверка совпадений

Verify the network's finality definition before drawing a conclusion.

## Ошибки и ограничения

Some public providers omit safe/finalized tags.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum mainnet official JSON-RPC endpoint and its finalised block"}
```

```json
{"evidence": [], "limitations": ["Some public providers omit safe/finalized tags."]}
```
