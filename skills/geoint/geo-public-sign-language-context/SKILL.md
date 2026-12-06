---
name: geo-public-sign-language-context
description: Use documented public signage languages to narrow a place claim.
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

Use documented public signage languages to narrow a place claim.

## Когда запускать

Scope the request to this question about a public subject. Use documented public signage languages to narrow a place claim.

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

1. Read whole visible signs and compare public municipal signage standards or naming policies with the identified landmark.
2. Apply this acceptance test. Distinguish official administrative language from advertisements or tourist translations.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Distinguish official administrative language from advertisements or tourist translations. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Check transit agency design standards if the sign is at a station.

## Проверка совпадений

Distinguish official administrative language from advertisements or tourist translations.

## Ошибки и ограничения

Language can be shared across many regions.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["Language can be shared across many regions."]}
```
