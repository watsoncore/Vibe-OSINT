---
name: geo-osm-way-history-proof
description: Check whether a public feature's map geometry changed or only its tags
  changed.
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

Check whether a public feature's map geometry changed or only its tags changed.

## Когда запускать

Scope the request to this question about a public subject. Check whether a public feature's map geometry changed or only its tags changed.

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

1. Open OpenStreetMap way history for the exact element ID and compare ordered nodes and tags across versions.
2. Apply this acceptance test. Compare timestamps and changeset, then corroborate with imagery or an official map.
3. Record the canonical source URL, observed date, quoted field or line, and coverage.

## LLM-assisted research

Give the model the retrieved evidence and this check. Compare timestamps and changeset, then corroborate with imagery or an official map. Require a question tied to an existing citation. Read the primary record before accepting the conclusion.

## Pivoting

Follow constituent node histories when the way geometry moved without a new tag.

## Проверка совпадений

Compare timestamps and changeset, then corroborate with imagery or an official map.

## Ошибки и ограничения

A map edit date is not a construction date.

## Формат результата

Use `evidence[]` with `source_url`, `observation` and `state`. Document the missing field or coverage in `limitations[]` when the test cannot be completed.

## Пример запуска

Use the example subject with the procedure above and preserve the source response. This example shows the output when the check is inconclusive.

```json
{"subject": "Tower Bridge, London"}
```

```json
{"evidence": [], "limitations": ["A map edit date is not a construction date."]}
```
