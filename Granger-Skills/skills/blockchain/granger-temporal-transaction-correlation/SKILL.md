---
name: granger-temporal-transaction-correlation
description: Сверить последовательность и задержки ончейн-событий при разных часах, финальности и точности
  времени.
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
  title: Temporal Transaction Correlation
  triggers: временная корреляция транзакций
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Фиксируйте блок/слот, индекс операции, время блока, наблюдения и финальности отдельно. Сопоставьте неопределённость часов.

## Проверка

Упорядочь события по блокам/слотам и индексам. Для двух сетей сравни временные интервалы только после согласования протокольного ID, часов и финальности.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Укажи допустимый диапазон задержки. Время получения индексатором не является временем блока. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
