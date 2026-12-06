---
name: report-hash-bundle-compatibility
description: Verify that an exported case bundle preserves hashes after transfer.
version: 1.0.0
category: report-generation
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - llm
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Verify that an exported case bundle preserves hashes after transfer.

## Когда запускать

Scope the request to this question about a public subject. Verify that an exported case bundle preserves hashes after transfer.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. Recalculate digests from the exact unpacked paths and compare manifest values.
2. Apply this acceptance test. Check archive vs individual file digest and permissions before recording mismatch.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check archive vs individual file digest and permissions before recording mismatch. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Regenerate manifest using exact package revision if needed.

## Проверка совпадений

Check archive vs individual file digest and permissions before recording mismatch.

## Ошибки и ограничения

Line-ending conversion changes byte hashes.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["Line-ending conversion changes byte hashes."]}
```
