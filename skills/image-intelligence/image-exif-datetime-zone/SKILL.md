---
name: image-exif-datetime-zone
description: Evaluate how much time precision an original image metadata timestamp
  supports.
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

Evaluate how much time precision an original image metadata timestamp supports.

## Когда запускать

Scope the request to this question about a public subject. Evaluate how much time precision an original image metadata timestamp supports.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Read DateTimeOriginal, SubSecTimeOriginal and OffsetTimeOriginal using exiftool on the authorized local copy.
2. Apply this acceptance test. Only convert to UTC with a documented offset or independently supported time zone.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Only convert to UTC with a documented offset or independently supported time zone. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check public event timing or the original upload record.

## Проверка совпадений

Only convert to UTC with a documented offset or independently supported time zone.

## Ошибки и ограничения

EXIF can reflect camera clock drift and manual edits.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["EXIF can reflect camera clock drift and manual edits."]}
```
