---
name: image-exif-orientation-normalization
description: Check whether apparent mirroring or rotation comes from orientation metadata.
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

Check whether apparent mirroring or rotation comes from orientation metadata.

## Когда запускать

Scope the request to this question about a public subject. Check whether apparent mirroring or rotation comes from orientation metadata.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Run exiftool -Orientation -ImageWidth -ImageHeight file.jpg and compare unmodified pixels with viewer rendering.
2. Apply this acceptance test. Record EXIF orientation and viewer transform separately before comparing geometry.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record EXIF orientation and viewer transform separately before comparing geometry. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Repeat landmarks or text reading in normalized orientation.

## Проверка совпадений

Record EXIF orientation and viewer transform separately before comparing geometry.

## Ошибки и ограничения

A social platform's derivative may have baked in rotation and removed tags.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["A social platform's derivative may have baked in rotation and removed tags."]}
```
