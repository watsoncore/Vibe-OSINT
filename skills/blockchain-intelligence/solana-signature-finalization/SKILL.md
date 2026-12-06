---
name: solana-signature-finalization
description: Verify the observed status of a supplied Solana signature.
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

Verify the observed status of a supplied Solana signature.

## Когда запускать

Scope the request to this question about a public subject. Verify the observed status of a supplied Solana signature.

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

1. Use getSignatureStatuses for the precise signature and record slot, err and confirmationStatus.
2. Apply this acceptance test. Distinguish null response, failed execution and finalized success.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish null response, failed execution and finalized success. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read getTransaction with compatible maxSupportedTransactionVersion if needed.

## Проверка совпадений

Distinguish null response, failed execution and finalized success.

## Ошибки и ограничения

Historical transaction support varies by provider.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Solana mainnet-beta slot with its canonical block and one signature copied from its transactions"}
```

```json
{"evidence": [], "limitations": ["Historical transaction support varies by provider."]}
```
