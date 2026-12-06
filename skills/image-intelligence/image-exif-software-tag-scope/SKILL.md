---
name: image-exif-software-tag-scope
description: Interpret the meaning of an image editing software tag.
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

Interpret the meaning of an image editing software tag.

## Когда запускать

Scope the request to this question about a public subject. Interpret the meaning of an image editing software tag.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Use exiftool on the authorized file and compare Software, MakerNotes and photo editor export time if present.
2. Apply this acceptance test. Record software marker as provenance metadata only. Evaluate visible edits with separate evidence.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record software marker as provenance metadata only. Evaluate visible edits with separate evidence. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare with a version or manufacturer metadata from the owner.

## Проверка совпадений

Record software marker as provenance metadata only. Evaluate visible edits with separate evidence.

## Ошибки и ограничения

A tag can be written by a normal export pipeline.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["A tag can be written by a normal export pipeline."]}
```
