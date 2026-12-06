---
name: gansar-snapshot-resume-diff
description: Measure which visible observations changed after resuming one Gansar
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

Measure which visible observations changed after resuming one Gansar snapshot.

## Когда запускать

Scope the request to this question about a public subject. Measure which visible observations changed after resuming one Gansar snapshot.

## Входные данные

`subject` is a public wallet address, an explicitly scoped list of addresses, or a Gansar snapshot ID, as indicated in the procedure. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`vibe-gansar`, `vibe-osint`.

- [Primary documentation 1](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md)

## Порядок исследования

1. Read the original snapshot and the section pages relevant to the question. Use gansar_resume_investigation with the same collection limit and read the corresponding pages of the child.
2. Apply this acceptance test. Match parent_id and compare rows by chain, kind, source and key. Record added rows, field changes and upstream state changes separately from pagination differences.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match parent_id and compare rows by chain, kind, source and key. Record added rows, field changes and upstream state changes separately from pagination differences. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

If an important row changed, follow its public evidence URL and keep both observation timestamps in the case.

## Проверка совпадений

Match parent_id and compare rows by chain, kind, source and key. Record added rows, field changes and upstream state changes separately from pagination differences.

## Ошибки и ограничения

A bounded snapshot may omit an older row. An expired or evicted parent gives no basis for a diff.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "The snapshot ID returned by gansar_investigate_address for public Ethereum address 0x0000000000000000000000000000000000000000"}
```

```json
{"evidence": [], "limitations": ["A bounded snapshot may omit an older row. An expired or evicted parent gives no basis for a diff."]}
```
