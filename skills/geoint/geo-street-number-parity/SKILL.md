---
name: geo-street-number-parity
description: Verify an official public address from street numbering patterns.
version: 1.0.0
category: geoint
implementation: methodological
requires:
  providers: []
  tools:
  - browser
  - openstreetmap
  - nasa-worldview
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
---

## Назначение

Verify an official public address from street numbering patterns.

## Когда запускать

Scope the request to this question about a public subject. Verify an official public address from street numbering patterns.

## Входные данные

`subject` is a public landmark, public region, or authorized area with dates and source material. Resolve its canonical spelling before following the procedure.

## Источники и инструменты

`browser`, `openstreetmap`, `nasa-worldview`.

- [Primary documentation 1](https://www.openstreetmap.org/help)
- [Primary documentation 2](https://wiki.openstreetmap.org/wiki/Overpass_API)
- [Primary documentation 3](https://worldview.earthdata.nasa.gov/)
- [Primary documentation 4](https://www.usgs.gov/tools/earthexplorer)
- [Primary documentation 5](https://browser.dataspace.copernicus.eu/)

## Порядок исследования

1. Read municipal addressing guidance and compare nearby public addresses in the published gazetteer.
2. Apply this acceptance test. Check the correct numbering direction, parity and locality. Avoid collecting residential addresses.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Check the correct numbering direction, parity and locality. Avoid collecting residential addresses. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Confirm the public building's own contact record.

## Проверка совпадений

Check the correct numbering direction, parity and locality. Avoid collecting residential addresses.

## Ошибки и ограничения

Some blocks use nonstandard numbering or renumbering.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Some blocks use nonstandard numbering or renumbering."]}
```
