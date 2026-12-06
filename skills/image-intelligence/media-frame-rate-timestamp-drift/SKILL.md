---
name: media-frame-rate-timestamp-drift
description: Measure whether frame numbers and video times map correctly in a variable-frame-rate
  file.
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

Measure whether frame numbers and video times map correctly in a variable-frame-rate file.

## Когда запускать

Scope the request to this question about a public subject. Measure whether frame numbers and video times map correctly in a variable-frame-rate file.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Run ffprobe with -show_frames for a bounded relevant interval and compare best-effort timestamps.
2. Apply this acceptance test. Avoid deriving time solely as frame number divided by advertised FPS.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Avoid deriving time solely as frame number divided by advertised FPS. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Use timecoded playback or subtitle sync to identify a clip boundary.

## Проверка совпадений

Avoid deriving time solely as frame number divided by advertised FPS.

## Ошибки и ограничения

A container may report average and nominal rates differently.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local MP4 copy of a public lecture, with its published page and the timecode under review"}
```

```json
{"evidence": [], "limitations": ["A container may report average and nominal rates differently."]}
```
