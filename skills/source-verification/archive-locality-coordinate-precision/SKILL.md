---
name: archive-locality-coordinate-precision
description: Check historical place coordinates recorded in a preservation catalog.
version: 1.0.0
category: source-verification
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - internet-archive
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Check historical place coordinates recorded in a preservation catalog.

## Когда запускать

Scope the request to this question about a public subject. Check historical place coordinates recorded in a preservation catalog.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Compare collection place label with a historical gazetteer and recording date, then record coordinate precision.
2. Apply this acceptance test. Place tags may refer to depicted landscape, photographer location or collection location. Label the role.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Place tags may refer to depicted landscape, photographer location or collection location. Label the role. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare the original map sheet or page description.

## Проверка совпадений

Place tags may refer to depicted landscape, photographer location or collection location. Label the role.

## Ошибки и ограничения

Georeferenced coordinates may represent a town centroid rather than the photographed position.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Georeferenced coordinates may represent a town centroid rather than the photographed position."]}
```
