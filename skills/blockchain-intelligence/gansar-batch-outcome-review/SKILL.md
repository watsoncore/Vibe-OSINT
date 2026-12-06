---
name: gansar-batch-outcome-review
description: Separate successful address collections, upstream misses and input errors
  from a Gansar batch.
version: 1.0.0
category: blockchain-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - vibe-gansar
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Separate successful address collections, upstream misses and input errors from a Gansar batch.

## Когда запускать

Scope the request to this question about a public subject. Separate successful address collections, upstream misses and input errors from a Gansar batch.

## Входные данные

`subject` is a public wallet address, an explicitly scoped list of addresses, or a Gansar snapshot ID, as indicated in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`vibe-gansar`, `vibe-osint`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Submit up to eight public addresses with explicit networks via gansar_start_batch. Poll gansar_batch_status and map each input index back to the original addresses before opening completed snapshots.
2. Apply this acceptance test. Compare every successful snapshot’s address and network with the original indexed input. Keep error codes as separate rows and verify provider coverage in each successful snapshot.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare every successful snapshot’s address and network with the original indexed input. Keep error codes as separate rows and verify provider coverage in each successful snapshot. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Resume only the partial snapshots that can benefit from more collection. Correct and resubmit invalid inputs as a separate batch.

## Проверка совпадений

Compare every successful snapshot’s address and network with the original indexed input. Keep error codes as separate rows and verify provider coverage in each successful snapshot.

## Ошибки и ограничения

Batch status is process-local. Save the completed snapshot IDs before restarting the service.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Ethereum and Avalanche public address 0x0000000000000000000000000000000000000000 as two explicitly scoped requests"}
```

```json
{"evidence": [], "limitations": ["Batch status is process-local. Save the completed snapshot IDs before restarting the service."]}
```
