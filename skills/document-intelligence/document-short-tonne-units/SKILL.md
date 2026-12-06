---
name: document-short-tonne-units
description: Prevent a unit error when comparing public data on mass, energy or area.
version: 1.0.0
category: document-intelligence
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - exiftool
  - poppler
  - llm
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Prevent a unit error when comparing public data on mass, energy or area.

## Когда запускать

Scope the request to this question about a public subject. Prevent a unit error when comparing public data on mass, energy or area.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Capture exact printed unit and source unit definitions; convert only after linking the conversion basis.
2. Apply this acceptance test. Distinguish metric tonne, short ton and long ton where relevant.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish metric tonne, short ton and long ton where relevant. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check authorized raw values for hidden scale factors.

## Проверка совпадений

Distinguish metric tonne, short ton and long ton where relevant.

## Ошибки и ограничения

Rounding and reported unit conventions can alter comparable totals.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public statistical table with US short tons and the source publisher's conversion note"}
```

```json
{"evidence": [], "limitations": ["Rounding and reported unit conventions can alter comparable totals."]}
```
