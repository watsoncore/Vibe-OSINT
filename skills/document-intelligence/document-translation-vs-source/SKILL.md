---
name: document-translation-vs-source
description: Check a translated claim against the official source-language paragraph.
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

Check a translated claim against the official source-language paragraph.

## Когда запускать

Scope the request to this question about a public subject. Check a translated claim against the official source-language paragraph.

## Входные данные

`subject` is an authorized local copy of a public document plus its original URL and the claim being inspected. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `exiftool`, `poppler`, `llm`.

- [Primary documentation 1](https://www.loc.gov/preservation/digital/formats/)
- [Primary documentation 2](https://www.w3.org/TR/annotation-model/)
- [Primary documentation 3](https://www.archives.gov/research/catalog/lcdrg)
- [Primary documentation 4](https://www.xpdfreader.com/pdftotext-man.html)

## Порядок исследования

1. Open both verified editions, align paragraph or section IDs and compare wording after noting translator/source.
2. Apply this acceptance test. Distinguish official, certified and machine interpretations. Quote the original for normative or disputed claims.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish official, certified and machine interpretations. Quote the original for normative or disputed claims. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check if both editions are declared authoritative by the publisher.

## Проверка совпадений

Distinguish official, certified and machine interpretations. Quote the original for normative or disputed claims.

## Ошибки и ограничения

Translations can omit qualifiers or follow different revisions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A public agency's English translation and original-language notice for the same release ID"}
```

```json
{"evidence": [], "limitations": ["Translations can omit qualifiers or follow different revisions."]}
```
