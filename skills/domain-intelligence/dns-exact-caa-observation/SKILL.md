---
name: dns-exact-caa-observation
description: Read CAA records from Google Public DNS at one exact owner name.
version: 1.0.0
category: domain-intelligence
implementation: executable
requires:
  providers:
  - google-doh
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

Read CAA records from Google Public DNS at one exact owner name.

## Когда запускать

Use this workflow when you have the exact public key for the primary record.

## Входные данные

`value` is the canonical source key, for example `google.com`.

## Источники и инструменты

Run `vibe-osint` against the [provider API at google-doh](https://developers.google.com/speed/public-dns/docs/doh/json).

## Порядок исследования

Keep answers with type 257 and the queried owner only. Record flags, issuer parameter, TTL and the resolver AD flag.

## LLM-assisted research

Give the model the returned observation ID and the following comparison question. Inspect the parent separately when you need the effective policy for a delegated name.

## Pivoting

Inspect the parent separately when you need the effective policy for a delegated name.

## Проверка совпадений

Save the observed key and date with the URL. Keep answers with type 257 and the queried owner only. Record flags, issuer parameter, TTL and the resolver AD flag.

## Ошибки и ограничения

Empty exact-owner answers leave ancestor policy unresolved. Cached data is time-bound.

## Формат результата

Store the source URL and structured metadata with `source=google-doh`. Read provider state from `outcomes`.

## Пример запуска

```powershell
vibe-osint run dns-exact-caa-observation google.com --case public-record
```

```json
{"value": "google.com"}
```

```json
{"outcomes": [{"provider": "google-doh", "state": "ok"}]}
```
