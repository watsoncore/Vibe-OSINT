---
name: image-cutout-background-check
description: Assess whether visually different backgrounds indicate compositing or
  cropping.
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

Assess whether visually different backgrounds indicate compositing or cropping.

## Когда запускать

Scope the request to this question about a public subject. Assess whether visually different backgrounds indicate compositing or cropping.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Compare authorized fixed edges, full source frames, lighting and publication versions; document objective observations.
2. Apply this acceptance test. Require repeated spatial inconsistency and original-source comparison before inferring compositing.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Require repeated spatial inconsistency and original-source comparison before inferring compositing. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check alternate official frames or burst images.

## Проверка совпадений

Require repeated spatial inconsistency and original-source comparison before inferring compositing.

## Ошибки и ограничения

Sharpening and segmentation by a platform can produce edge halos.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["Sharpening and segmentation by a platform can produce edge halos."]}
```
