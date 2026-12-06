---
name: federal-register-record
description: Retrieve official US Federal Register metadata for an exact document
  number.
version: 1.0.0
category: company-intelligence
implementation: executable
requires:
  providers:
  - federal-register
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

Retrieve official US Federal Register metadata for an exact document number.

## Когда запускать

Use this workflow when you have the exact public key for the primary record.

## Входные данные

`value` is the canonical source key, for example `2024-12240`.

## Источники и инструменты

Run `vibe-osint` against the [provider API at federal-register](https://www.federalregister.gov/developers/documentation/api/v1).

## Порядок исследования

Match document_number. Keep the publication date and any effective date in separate fields. Read title and document type from the official record.

## LLM-assisted research

Give the model the returned observation ID and the following comparison question. Follow the registrar permalink to check corrections, effective-date changes and the official PDF.

## Pivoting

Follow the registrar permalink to check corrections, effective-date changes and the official PDF.

## Проверка совпадений

Save the observed key and date with the URL. Match document_number. Keep the publication date and any effective date in separate fields. Read title and document type from the official record.

## Ошибки и ограничения

A publication record alone does not establish a regulation’s present effect.

## Формат результата

Store the source URL and structured metadata with `source=federal-register`. Read provider state from `outcomes`.

## Пример запуска

```powershell
vibe-osint run federal-register-record 2024-12240 --case public-record
```

```json
{"value": "2024-12240"}
```

```json
{"outcomes": [{"provider": "federal-register", "state": "ok"}]}
```
