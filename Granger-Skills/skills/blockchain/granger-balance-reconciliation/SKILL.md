---
name: granger-balance-reconciliation
description: Сверить точные балансы на одной высоте и разложить остаток по подтверждаемым причинам.
version: 1.1.0
category: blockchain
implementation: methodological
requires:
  providers: []
  tools:
  - blockchain_gansar
  - evidence_get
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Balance Reconciliation
  triggers: точная сверка ончейн балансов
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Снимки с сетью, активом, блоком/seqno, источником, исходным числом и decimals. Для Gansar используй balances и provider health; Blockscout coin_balance выражен в wei.

## Проверка

Сначала сравни сеть, актив (TON и jetton разделяй по master), блок и семантику поля. Вернись к amount_wei или другому точному raw integer. Передай десятичные ЦЕЛЫЕ СТРОКИ в calculate_public_analysis (integer_difference) или в Python int/BigInt. Используй результат инструмента. При расхождении одного блока укажи оба ID. Старые состояния сравнивай отдельно; не отправляй округлённые поля.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Храни сумму строкой. Округление интерфейса не участвует в расчёте. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Без точной арифметики оставь число расхождения непроверенным. Назови отсутствующую независимую проверку и проверь, что актив, высота и decimals сопоставимы. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
