---
name: tron-account-permission-context
description: Document published public multisignature permission thresholds without
  action.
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

Document published public multisignature permission thresholds without action.

## Когда запускать

Scope the request to this question about a public subject. Document published public multisignature permission thresholds without action.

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

1. Read public account permission metadata and capture type, threshold and number of keys.
2. Apply this acceptance test. Check permission ID and relevant operation scope; skip key details unnecessary to the report.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check permission ID and relevant operation scope; skip key details unnecessary to the report. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare public account update transactions for change chronology.

## Проверка совпадений

Check permission ID and relevant operation scope; skip key details unnecessary to the report.

## Ошибки и ограничения

Active permissions can vary by transaction operation.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tron mainnet account TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t"}
```

```json
{"evidence": [], "limitations": ["Active permissions can vary by transaction operation."]}
```
