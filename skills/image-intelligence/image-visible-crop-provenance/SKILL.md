---
name: image-visible-crop-provenance
description: Verify whether a circulated image crops nearby evidence from its source.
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

Verify whether a circulated image crops nearby evidence from its source.

## Когда запускать

Scope the request to this question about a public subject. Verify whether a circulated image crops nearby evidence from its source.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Compare the complete public source image and derivative by aligning fixed features and inspecting excluded margins.
2. Apply this acceptance test. Record crop boundaries and any change in apparent context before quoting the image.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record crop boundaries and any change in apparent context before quoting the image. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Open the photographer or publisher's full caption.

## Проверка совпадений

Record crop boundaries and any change in apparent context before quoting the image.

## Ошибки и ограничения

A crop may be purely editorial and does not establish intent.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["A crop may be purely editorial and does not establish intent."]}
```
