---
name: usgs-event-catalog
description: Verify the time, coordinates and magnitude scale of a catalogued earthquake.
version: 1.0.0
category: geolocation
implementation: executable
requires:
  providers:
  - usgs-event
  tools:
  - vibe-osint
  env: []
inputs:
- value
outputs:
- findings
- relationships
- outcomes
---

## Назначение

Verify the time, coordinates and magnitude scale of a catalogued earthquake.

## Когда запускать

Use this workflow when you have the exact public key for the primary record.

## Входные данные

`value` is the canonical source key, for example `us6000jllz`.

## Источники и инструменты

Run `vibe-osint` against the [provider API at usgs-event](https://earthquake.usgs.gov/fdsnws/event/1/).

## Порядок исследования

Match the USGS event ID. Read GeoJSON coordinates in longitude, latitude, depth order. Check the review status and magnitude scale.

## LLM-assisted research

Give the model the returned observation ID and the following comparison question. Compare event parameters from the same observation revision before using the event as context for other evidence.

## Pivoting

Compare event parameters from the same observation revision before using the event as context for other evidence.

## Проверка совпадений

Save the observed key and date with the URL. Match the USGS event ID. Read GeoJSON coordinates in longitude, latitude, depth order. Check the review status and magnitude scale.

## Ошибки и ограничения

An automatic earthquake solution can be revised after analyst review.

## Формат результата

Store the source URL and structured metadata with `source=usgs-event`. Read provider state from `outcomes`.

## Пример запуска

```powershell
vibe-osint run usgs-event-catalog us6000jllz --case public-record
```

```json
{"value": "us6000jllz"}
```

```json
{"outcomes": [{"provider": "usgs-event", "state": "ok"}]}
```
