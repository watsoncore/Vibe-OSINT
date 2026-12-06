---
name: media-video-audio-offset
description: Verify synchronization across a documented public event clip.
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

Verify synchronization across a documented public event clip.

## Когда запускать

Scope the request to this question about a public subject. Verify synchronization across a documented public event clip.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Compare visible lips or event markers to sound in a few timestamps and inspect stream start offsets.
2. Apply this acceptance test. Report consistent offset or drift and keep measurement uncertainty.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Report consistent offset or drift and keep measurement uncertainty. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check redundant official audio stream or earlier source encode.

## Проверка совпадений

Report consistent offset or drift and keep measurement uncertainty.

## Ошибки и ограничения

Speech editing or frame interpolation can change apparent alignment.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local MP4 copy of a public lecture, with its published page and the timecode under review"}
```

```json
{"evidence": [], "limitations": ["Speech editing or frame interpolation can change apparent alignment."]}
```
