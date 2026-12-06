---
name: archive-digital-preservation-rights
description: Read the explicit rights statement for reuse of a public archival item.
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

Read the explicit rights statement for reuse of a public archival item.

## Когда запускать

Scope the request to this question about a public subject. Read the explicit rights statement for reuse of a public archival item.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Open rights or license metadata, check whether it applies to the item, collection or digital scan.
2. Apply this acceptance test. Keep rights and access statements separate and retain their URLs as citations.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Keep rights and access statements separate and retain their URLs as citations. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check author, version and jurisdiction for an independent rights issue where needed.

## Проверка совпадений

Keep rights and access statements separate and retain their URLs as citations.

## Ошибки и ограничения

Public visibility does not itself establish an unrestricted license.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public archive image detail page and its rights and access statement"}
```

```json
{"evidence": [], "limitations": ["Public visibility does not itself establish an unrestricted license."]}
```
