---
name: image-perceptual-hash-near-match
description: Use a visual hash to cluster near-identical authorized public images
  for review.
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

Use a visual hash to cluster near-identical authorized public images for review.

## Когда запускать

Scope the request to this question about a public subject. Use a visual hash to cluster near-identical authorized public images for review.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Calculate pHash on local copies and independently record SHA-256 and dimensions.
2. Apply this acceptance test. Use visual inspection and shared fixed features to evaluate candidates. Record threshold before grouping.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Use visual inspection and shared fixed features to evaluate candidates. Record threshold before grouping. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check timestamped primary sources for candidate provenance.

## Проверка совпадений

Use visual inspection and shared fixed features to evaluate candidates. Record threshold before grouping.

## Ошибки и ограничения

Distance thresholds vary with crop, rotation and collage.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["Distance thresholds vary with crop, rotation and collage."]}
```
