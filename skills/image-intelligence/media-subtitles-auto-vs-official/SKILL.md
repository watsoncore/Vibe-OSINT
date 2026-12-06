---
name: media-subtitles-auto-vs-official
description: Identify whether a public caption text was human supplied or generated.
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

Identify whether a public caption text was human supplied or generated.

## Когда запускать

Scope the request to this question about a public subject. Identify whether a public caption text was human supplied or generated.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Read the platform track label and caption provenance, then listen to the exact phrase.
2. Apply this acceptance test. Quote verified audio when available and record any paraphrase or translation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Quote verified audio when available and record any paraphrase or translation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Compare transcript on the publisher's official page.

## Проверка совпадений

Quote verified audio when available and record any paraphrase or translation.

## Ошибки и ограничения

Automatic subtitles can insert or omit negation and names.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local MP4 copy of a public lecture, with its published page and the timecode under review"}
```

```json
{"evidence": [], "limitations": ["Automatic subtitles can insert or omit negation and names."]}
```
