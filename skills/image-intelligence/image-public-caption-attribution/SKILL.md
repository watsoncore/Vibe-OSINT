---
name: image-public-caption-attribution
description: Verify whether a caption describes the exact image or its collection.
version: 1.0.0
category: image-intelligence
implementation: instrumental
requires:
  providers: []
  tools:
  - browser
  - ffprobe
  - exiftool
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Verify whether a caption describes the exact image or its collection.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a caption describes the exact image or its collection.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Open official image record and inspect item accession, captions and collection notes.
2. Apply this acceptance test. Match filename or image ID and precise setting, people roles or date only when explicitly public and relevant.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match filename or image ID and precise setting, people roles or date only when explicitly public and relevant. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare related items for captions recycled across the series.

## Проверка совпадений

Match filename or image ID and precise setting, people roles or date only when explicitly public and relevant.

## Ошибки и ограничения

A general collection caption can refer to multiple events.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["A general collection caption can refer to multiple events."]}
```
