---
name: granger-token-flow-correlation
description: Сопоставить движения токена по каноническому контракту, единицам и событиям исполнения.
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
  title: Token Flow Correlation
  triggers: сверка потоков токенов
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Храните network+contract/master, raw integer, decimals по состоянию контракта, txid и log/instruction index. Разведите mint, burn и transfer.

## Проверка

Группируй по сети, контракту/master и индексу события. Пересчитай базовые единицы по версии decimals; отдельно mint, burn, wrap, комиссии и fee-on-transfer.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Сопоставляй активы по проверенному mapping. При расхождении receipt и индексатора сохрани исходные целые. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
