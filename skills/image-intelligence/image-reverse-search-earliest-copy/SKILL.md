---
name: image-reverse-search-earliest-copy
description: Find the earliest available context for an already public image.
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

Find the earliest available context for an already public image.

## Когда запускать

Scope the request to this question about a public subject. Find the earliest available context for an already public image.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Use an authorized reverse-image service or textual search for unique visible features and check dates on original pages.
2. Apply this acceptance test. Compare actual image content and dated records; record oldest verified instance, independent of likely first creation.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare actual image content and dated records; record oldest verified instance, independent of likely first creation. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open archived copies when timestamps look changed.

## Проверка совпадений

Compare actual image content and dated records; record oldest verified instance, independent of likely first creation.

## Ошибки и ограничения

Reverse-image engines index incompletely.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["Reverse-image engines index incompletely."]}
```
