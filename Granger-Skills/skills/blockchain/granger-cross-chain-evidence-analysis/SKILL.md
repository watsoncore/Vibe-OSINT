---
name: granger-cross-chain-evidence-analysis
description: Связать публичные операции двух сетей по проверяемому сообщению моста и состоянию расчёта.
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
  title: Cross-Chain Evidence Analysis
  triggers: сверка межсетевых доказательств
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Запишите chain ID, источник и получателя сообщения, депозит, message ID, destination receipt, mapped asset и единицы.

## Проверка

Проверь канонический message ID/nonce с доменом, chain ID, успешный маршрут, finality и mapping актива. Проследи повтор relay или refund отдельно.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Сохрани точные ID и статусы с обеих сторон. Те же суммы и одинаковый адрес сети не связывают операции. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
