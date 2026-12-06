---
name: archive-date-bounding
description: Bracket when a publicly documented change first appears in available
  archives.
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

Bracket when a publicly documented change first appears in available archives.

## Когда запускать

Scope the request to this question about a public subject. Bracket when a publicly documented change first appears in available archives.

## Входные данные

`subject` is a public URL, archive accession or documented timestamp. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `internet-archive`, `llm`.

- [Primary documentation 1](https://www.loc.gov/apis/)
- [Primary documentation 2](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 3](https://archive.org/developers/)
- [Primary documentation 4](https://web.archive.org/)

## Порядок исследования

1. Select a last capture without the change and a first capture with it, then verify both direct records.
2. Apply this acceptance test. Report an interval bounded by captures rather than an exact date from an archival sampling gap.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Report an interval bounded by captures rather than an exact date from an archival sampling gap. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check original announcement date from an official source inside that interval.

## Проверка совпадений

Report an interval bounded by captures rather than an exact date from an archival sampling gap.

## Ошибки и ограничения

Older snapshots can be sparse or omit dynamically generated parts.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "https://www.w3.org/"}
```

```json
{"evidence": [], "limitations": ["Older snapshots can be sparse or omit dynamically generated parts."]}
```
