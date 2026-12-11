---
name: granger-transaction-pattern-analysis
description: Проверить повторяемый класс ончейн-операций по исполнению, ролям и покрытию.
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
  title: Transaction Pattern Analysis
  triggers: паттерны транзакций
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Ключ операции включает сеть, хеш и индекс инструкции либо лога. Сохраните статус, контракт и исходную строку суммы.

## Проверка

Собери подтверждённые операции по сети, хешу и индексу. Сгруппируй по роли аккаунта и типу события; удали повторы поставщиков и воспроизведи частоту в отдельном равном окне.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Покажи независимые повторения, записи вне паттерна и влияние ограничений выборки. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
