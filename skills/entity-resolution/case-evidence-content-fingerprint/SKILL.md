---
name: case-evidence-content-fingerprint
description: Detect exact duplicate artifacts among public case materials.
version: 1.0.0
category: entity-resolution
implementation: methodological
requires:
  providers: []
  tools:
  - llm
  - browser
  - sqlite
  - vibe-osint
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Detect exact duplicate artifacts among public case materials.

## Когда запускать

Scope the request to this question about a public subject. Detect exact duplicate artifacts among public case materials.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Hash authorized files with SHA-256 and compare byte counts, timestamps and source URLs.
2. Apply this acceptance test. Treat digest equality as byte equality. Preserve multiple acquisition paths in provenance.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Treat digest equality as byte equality. Preserve multiple acquisition paths in provenance. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare visual or text diffs when digests differ.

## Проверка совпадений

Treat digest equality as byte equality. Preserve multiple acquisition paths in provenance.

## Ошибки и ограничения

Identical files can have distinct publication histories.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["Identical files can have distinct publication histories."]}
```
