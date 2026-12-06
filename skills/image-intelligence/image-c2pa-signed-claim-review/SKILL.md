---
name: image-c2pa-signed-claim-review
description: Interpret C2PA assertions in public media without treating every signed
  claim as factual.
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

Interpret C2PA assertions in public media without treating every signed claim as factual.

## Когда запускать

Scope the request to this question about a public subject. Interpret C2PA assertions in public media without treating every signed claim as factual.

## Входные данные

`subject` is a public media URL or consented local media copy with original file provenance. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `ffprobe`, `exiftool`.

- [Primary documentation 1](https://ffmpeg.org/ffprobe.html)
- [Primary documentation 2](https://exiftool.org/)
- [Primary documentation 3](https://www.w3.org/TR/media-frags/)
- [Primary documentation 4](https://spec.c2pa.org/specifications/)

## Порядок исследования

1. Use a C2PA verifier such as c2patool on the authorized artifact and inspect validation state and signer.
2. Apply this acceptance test. Record verified integrity of signed assertions, identity trust and action claims separately.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Record verified integrity of signed assertions, identity trust and action claims separately. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow ingredient manifests and independent original source if they are available publicly.

## Проверка совпадений

Record verified integrity of signed assertions, identity trust and action claims separately.

## Ошибки и ограничения

Absence of credentials does not imply tampering.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "A publicly distributed C2PA demonstration image and the original signed file"}
```

```json
{"evidence": [], "limitations": ["Absence of credentials does not imply tampering."]}
```
