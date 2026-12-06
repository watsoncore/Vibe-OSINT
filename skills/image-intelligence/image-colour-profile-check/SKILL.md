---
name: image-colour-profile-check
description: Determine whether a color difference traces to ICC profile or displayed
  pixel content.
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

Determine whether a color difference traces to ICC profile or displayed pixel content.

## Когда запускать

Scope the request to this question about a public subject. Determine whether a color difference traces to ICC profile or displayed pixel content.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Inspect ICC profile and color space with exiftool or image tool, then compare in the same display profile.
2. Apply this acceptance test. Record profiles and conversion steps before citing color differences.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record profiles and conversion steps before citing color differences. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Cross-check the archived publisher original in a color-aware viewer.

## Проверка совпадений

Record profiles and conversion steps before citing color differences.

## Ошибки и ограничения

Browsers and screenshots can apply different color management.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "An authorized local copy of a public event image"}
```

```json
{"evidence": [], "limitations": ["Browsers and screenshots can apply different color management."]}
```
