---
name: tron-base58check-vs-hex
description: Verify whether two Tron address encodings refer to the same account.
version: 1.0.0
category: blockchain-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - gansar
  - solana-rpc
  - tonapi
  - tronscan
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Verify whether two Tron address encodings refer to the same account.

## Когда запускать

Scope the request to this question about a public subject. Verify whether two Tron address encodings refer to the same account.

## Входные данные

`subject` is a public address, event ID or asset identifier on the specific documented chain. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `gansar`, `solana-rpc`, `tonapi`, `tronscan`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)
- [Primary documentation 2](https://solana.com/docs/rpc)
- [Primary documentation 3](https://docs.ton.org/)
- [Primary documentation 4](https://developers.tron.network/)
- [Primary documentation 5](https://github.com/Blockstream/esplora/blob/master/API.md)

## Порядок исследования

1. Decode official Base58Check and compare 0x41 prefix and body bytes to the supplied hex representation.
2. Apply this acceptance test. Require correct checksum and network prefix before merging.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require correct checksum and network prefix before merging. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open authoritative public chain record with the accepted canonical format.

## Проверка совпадений

Require correct checksum and network prefix before merging.

## Ошибки и ограничения

Ethereum-style hex can represent a different chain after prefix removal.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tron mainnet account TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t"}
```

```json
{"evidence": [], "limitations": ["Ethereum-style hex can represent a different chain after prefix removal."]}
```
