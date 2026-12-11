---
name: granger-transaction-graph-analysis
description: Построить проверяемый мультиграф транзакций с сохранением вызовов, повторных рёбер и источников.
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
  title: Transaction Graph Analysis
  triggers: проверка транзакционного графа
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Определите роль вершины: адрес, tx, UTXO, контракт, asset. Для ребра храните chain, txid, индекс, направление и сумму raw.

## Проверка

Собери мультиграф chain+txid+index; адрес, UTXO и операция — разные сущности. Агрегируй только по одинаковому активу, направлению и периоду с целыми значениями.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Раскрой значимую сводную дугу до исходных ID. При несверенной комиссии или дублировании оставь несовпадение. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
