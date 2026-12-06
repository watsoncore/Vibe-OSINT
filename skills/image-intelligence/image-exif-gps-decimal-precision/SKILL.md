---
name: image-exif-gps-decimal-precision
description: Check whether volunteered media coordinates match the stated precision
  for a public scene.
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

Check whether volunteered media coordinates match the stated precision for a public scene.

## Когда запускать

Scope the request to this question about a public subject. Check whether volunteered media coordinates match the stated precision for a public scene.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Read GPS tags from the supplied image offline, compare decimal location with a public landmark and document precision.
2. Apply this acceptance test. Use sign and hemisphere together and omit unnecessary residential or personal locations.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use sign and hemisphere together and omit unnecessary residential or personal locations. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare authorized published map coordinates or camera direction.

## Проверка совпадений

Use sign and hemisphere together and omit unnecessary residential or personal locations.

## Ошибки и ограничения

Metadata may be stripped, edited or represent the camera position rather than the subject.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["Metadata may be stripped, edited or represent the camera position rather than the subject."]}
```
