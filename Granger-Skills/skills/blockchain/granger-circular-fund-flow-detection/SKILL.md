---
name: granger-circular-fund-flow-detection
description: Проверить временно допустимый возврат актива в направленном графе операций.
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
  title: Circular Fund Flow Detection
  triggers: циклический поток средств
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Разведите UTXO-входы/выходы, адресные операции и внутренние вызовы. Храните целые суммы и индексы.

## Проверка

Построй возможный цикл только по успешным однотипным операциям. Проверь строгий порядок блоков и индексов, исходные суммы/комиссии и притоки в промежуточные узлы.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Выдай дуги с ID и диапазон возвращённого объёма. Статический цикл и смешение оставляют происхождение средств открытым. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
