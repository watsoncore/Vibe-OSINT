---
name: gansar-archive-report-proof
description: Archive a Gansar report and retain a way to match its content to the
  snapshot.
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

Archive a Gansar report and retain a way to match its content to the snapshot.

## Когда запускать

Scope the request to this question about a public subject. Archive a Gansar report and retain a way to match its content to the snapshot.

## Входные данные

`subject` is a public wallet address, an explicitly scoped list of addresses, or a Gansar snapshot ID, as indicated in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`vibe-gansar`, `vibe-osint`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read gansar_investigation for the address, chains and collected_at values. Call gansar_export_snapshot for the required report format and keep the path, size and SHA-256 with that metadata.
2. Apply this acceptance test. Recompute the digest from the saved bytes and check that the document shows the target address and network. Confirm the snapshot sections used to support any conclusion.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Recompute the digest from the saved bytes and check that the document shows the target address and network. Confirm the snapshot sections used to support any conclusion. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

For an externally shared finding, cite the upstream record alongside the export digest.

## Проверка совпадений

Recompute the digest from the saved bytes and check that the document shows the target address and network. Confirm the snapshot sections used to support any conclusion.

## Ошибки и ограничения

The digest identifies these exact bytes. A new export can have different bytes and a PDF is static.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A live Gansar snapshot ID and requested format HTML or PDF"}
```

```json
{"evidence": [], "limitations": ["The digest identifies these exact bytes. A new export can have different bytes and a PDF is static."]}
```
