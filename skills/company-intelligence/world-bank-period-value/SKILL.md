---
name: world-bank-period-value
description: Look up one exact World Bank series, economy and annual period.
version: 1.0.0
category: company-intelligence
implementation: executable
requires:
  providers:
  - world-bank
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

Look up one exact World Bank series, economy and annual period.

## Когда запускать

Use this workflow when you have the exact public key for the primary record.

## Входные данные

`value` is the canonical source key, for example `NY.GDP.MKTP.CD:USA:2023`.

## Источники и инструменты

Run `vibe-osint` against the [provider API at world-bank](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information).

## Порядок исследования

Query the series for the exact period. Compare the indicator ID and year returned and record the country code and unit.

## LLM-assisted research

Give the model the returned observation ID and the following comparison question. Compare methodology notes and revision vintage before joining across series.

## Pivoting

Compare methodology notes and revision vintage before joining across series.

## Проверка совпадений

Save the observed key and date with the URL. Query the series for the exact period. Compare the indicator ID and year returned and record the country code and unit.

## Ошибки и ограничения

Null means the response lacks a value. Estimates and historical figures can be revised.

## Формат результата

Store the source URL and structured metadata with `source=world-bank`. Read provider state from `outcomes`.

## Пример запуска

```powershell
vibe-osint run world-bank-period-value NY.GDP.MKTP.CD:USA:2023 --case public-record
```

```json
{"value": "NY.GDP.MKTP.CD:USA:2023"}
```

```json
{"outcomes": [{"provider": "world-bank", "state": "ok"}]}
```
