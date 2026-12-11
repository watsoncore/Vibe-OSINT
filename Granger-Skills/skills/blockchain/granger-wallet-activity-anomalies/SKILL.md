---
name: granger-wallet-activity-anomalies
description: Найти необычные изменения активности кошелька с поправкой на покрытие источников.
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
  title: Wallet Activity Anomalies
  triggers: аномалии активности кошелька
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Зафиксируйте окно, высоты, лимиты страниц и health источников. Разведите активы, комиссии, входы, выходы, failed.

## Проверка

Раздели интервалы на равные по provider health, пагинации и доступным высотам. Используй медиану, хвосты сумм и доли failed; вскрой аномалию до операций и контрольного окна.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Проверь аирдроп, смену источника и дубли. При неполноте обозначь общий анализируемый интервал. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
