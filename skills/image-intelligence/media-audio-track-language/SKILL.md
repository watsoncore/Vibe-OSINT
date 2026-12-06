---
name: media-audio-track-language
description: Confirm which spoken language corresponds to a public audio track label.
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

Confirm which spoken language corresponds to a public audio track label.

## Когда запускать

Scope the request to this question about a public subject. Confirm which spoken language corresponds to a public audio track label.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Read codec and language tags with ffprobe, then listen to a brief authorized segment and compare subtitle language.
2. Apply this acceptance test. Distinguish dubbing, translation and original language. Attribute claims to the chosen track.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish dubbing, translation and original language. Attribute claims to the chosen track. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check the official delivery specification or alternate track.

## Проверка совпадений

Distinguish dubbing, translation and original language. Attribute claims to the chosen track.

## Ошибки и ограничения

Language tags can default to und or be mistranscribed.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local MP4 copy of a public lecture, with its published page and the timecode under review"}
```

```json
{"evidence": [], "limitations": ["Language tags can default to und or be mistranscribed."]}
```
