---
name: image-photo-creation-vs-upload
description: Distinguish when an image was taken from when a site published it.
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

Distinguish when an image was taken from when a site published it.

## Когда запускать

Scope the request to this question about a public subject. Distinguish when an image was taken from when a site published it.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Compare supplied metadata with the original public asset landing page and independent event chronology.
2. Apply this acceptance test. Record acquisition, upload and published dates as separate fields.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record acquisition, upload and published dates as separate fields. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read earlier archival captures or an official event gallery.

## Проверка совпадений

Record acquisition, upload and published dates as separate fields.

## Ошибки и ограничения

The upload date can follow creation by years.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["The upload date can follow creation by years."]}
```
