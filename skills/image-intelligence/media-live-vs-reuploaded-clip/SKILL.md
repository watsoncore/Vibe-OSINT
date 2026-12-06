---
name: media-live-vs-reuploaded-clip
description: Confirm whether the cited video is an original stream or later upload.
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

Confirm whether the cited video is an original stream or later upload.

## Когда запускать

Scope the request to this question about a public subject. Confirm whether the cited video is an original stream or later upload.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Compare public upload and stream dates, publisher channel ID, description credits and consistent frame groups.
2. Apply this acceptance test. Use source channel and earlier unaltered recording for confirmed chronology.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use source channel and earlier unaltered recording for confirmed chronology. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Search exact event title and organizer site for the original stream.

## Проверка совпадений

Use source channel and earlier unaltered recording for confirmed chronology.

## Ошибки и ограничения

A later upload can retain the original date in its title.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local MP4 copy of a public lecture, with its published page and the timecode under review"}
```

```json
{"evidence": [], "limitations": ["A later upload can retain the original date in its title."]}
```
