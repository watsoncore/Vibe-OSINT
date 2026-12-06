---
name: datacite-doi-relations
description: Read version and related-identifier assertions deposited for a DataCite
  DOI.
version: 1.0.0
category: scientific-records
implementation: executable
requires:
  providers:
  - datacite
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

Read version and related-identifier assertions deposited for a DataCite DOI.

## Когда запускать

Use this workflow when you have the exact public key for the primary record.

## Входные данные

`value` is the canonical source key, for example `10.5281/zenodo.1003150`.

## Источники и инструменты

Run `vibe-osint` against the [provider API at datacite](https://support.datacite.org/docs/api).

## Порядок исследования

Compare the DOI and read each relatedIdentifier alongside relationType and relatedIdentifierType. Record the declared direction.

## LLM-assisted research

Give the model the returned observation ID and the following comparison question. Open the version-specific identifier and verify whether it declares the reciprocal relationship.

## Pivoting

Open the version-specific identifier and verify whether it declares the reciprocal relationship.

## Проверка совпадений

Save the observed key and date with the URL. Compare the DOI and read each relatedIdentifier alongside relationType and relatedIdentifierType. Record the declared direction.

## Ошибки и ограничения

Repositories can omit related identifiers or deposit incomplete direction and version information.

## Формат результата

Store the source URL and structured metadata with `source=datacite`. Read provider state from `outcomes`.

## Пример запуска

```powershell
vibe-osint run datacite-doi-relations 10.5281/zenodo.1003150 --case public-record
```

```json
{"value": "10.5281/zenodo.1003150"}
```

```json
{"outcomes": [{"provider": "datacite", "state": "ok"}]}
```
