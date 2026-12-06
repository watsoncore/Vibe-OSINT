---
name: solana-ata-vs-wallet-account
description: Distinguish a token account from its authority address.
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

Distinguish a token account from its authority address.

## Когда запускать

Scope the request to this question about a public subject. Distinguish a token account from its authority address.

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

1. Read getAccountInfo with parsed encoding and validate account owner program and token authority field.
2. Apply this acceptance test. Record mint, token account and owner/authority separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record mint, token account and owner/authority separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check official associated-token-account derivation docs for a claimed ATA.

## Проверка совпадений

Record mint, token account and owner/authority separately.

## Ошибки и ограничения

An arbitrary token account need not be the canonical ATA.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta public wallet and mint So11111111111111111111111111111111111111112"}
```

```json
{"evidence": [], "limitations": ["An arbitrary token account need not be the canonical ATA."]}
```
