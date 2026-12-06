---
name: report-acquisition-manifest
description: Produce a verifiable manifest of acquired public artifacts.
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

Produce a verifiable manifest of acquired public artifacts.

## Когда запускать

Scope the request to this question about a public subject. Produce a verifiable manifest of acquired public artifacts.

## Входные данные

`subject` is a public case report, structured observations and source URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `llm`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://github.com/watsoncore/Vibe-OSINT)
- [Primary documentation 4](https://agentskills.io/specification)

## Порядок исследования

1. List exact canonical URLs, date/time, media type, byte hashes where downloaded and acquisition scope.
2. Apply this acceptance test. Match artifact hashes and URLs before citing.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match artifact hashes and URLs before citing. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare subsequent versions with original manifest entries.

## Проверка совпадений

Match artifact hashes and URLs before citing.

## Ошибки и ограничения

A manifest does not prove original authorship.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public case with a structured evidence ledger"}
```

```json
{"evidence": [], "limitations": ["A manifest does not prove original authorship."]}
```
