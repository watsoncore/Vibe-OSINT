---
name: image-recompression-version-clues
description: Identify which visible artifacts can arise from social-media re-encoding.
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

Identify which visible artifacts can arise from social-media re-encoding.

## Когда запускать

Scope the request to this question about a public subject. Identify which visible artifacts can arise from social-media re-encoding.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Compare JPEG dimensions, pixel-level differences and metadata of two authorized derivatives.
2. Apply this acceptance test. Separate resizing, quantization and watermark overlays from substantive image changes.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Separate resizing, quantization and watermark overlays from substantive image changes. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Read the oldest sourced copy or publisher's original format when permitted.

## Проверка совпадений

Separate resizing, quantization and watermark overlays from substantive image changes.

## Ошибки и ограничения

Double compression alone cannot prove manipulation or intent.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["Double compression alone cannot prove manipulation or intent."]}
```
