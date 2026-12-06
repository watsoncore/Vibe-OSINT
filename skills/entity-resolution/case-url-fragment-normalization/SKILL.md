---
name: case-url-fragment-normalization
description: Deduplicate citations to the same source while retaining passage anchors.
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

Deduplicate citations to the same source while retaining passage anchors.

## Когда запускать

Scope the request to this question about a public subject. Deduplicate citations to the same source while retaining passage anchors.

## Входные данные

`subject` is a case with explicit public evidence IDs, dates and URLs. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`llm`, `browser`, `sqlite`, `vibe-osint`.

- [Primary documentation 1](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 2](https://www.w3.org/TR/prov-dm/)
- [Primary documentation 3](https://www.iso.org/iso-8601-date-and-time-format.html)
- [Primary documentation 4](https://github.com/watsoncore/Vibe-OSINT)

## Порядок исследования

1. Normalize scheme/host and documented tracking params, then save meaningful anchors as citation location.
2. Apply this acceptance test. Compare rendered record ID and source semantics before merging URLs.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare rendered record ID and source semantics before merging URLs. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Group evidence by original source with precise page or anchor notes.

## Проверка совпадений

Compare rendered record ID and source semantics before merging URLs.

## Ошибки и ограничения

Fragments may address different sections without representing separate sources.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public organization with two conflicting cited records"}
```

```json
{"evidence": [], "limitations": ["Fragments may address different sections without representing separate sources."]}
```
