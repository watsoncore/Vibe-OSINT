---
name: media-timecode-offset
description: Verify where a source clip begins relative to its published timecode.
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

Verify where a source clip begins relative to its published timecode.

## Когда запускать

Scope the request to this question about a public subject. Verify where a source clip begins relative to its published timecode.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Read ffprobe format start_time, stream timestamps and any legitimate embedded timecode track.
2. Apply this acceptance test. Match chosen frame visually and note offset before creating a citation fragment.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Match chosen frame visually and note offset before creating a citation fragment. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open a player URL with a time fragment to verify reference precision.

## Проверка совпадений

Match chosen frame visually and note offset before creating a citation fragment.

## Ошибки и ограничения

A player clock can start at zero even if stream PTS is offset.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local MP4 copy of a public lecture, with its published page and the timecode under review"}
```

```json
{"evidence": [], "limitations": ["A player clock can start at zero even if stream PTS is offset."]}
```
