---
name: granger-circular-relationships
description: Различить замкнутые отношения одинаковой семантики и циклы, появившиеся при смешении типов
  рёбер.
version: 1.1.0
category: graph
implementation: methodological
requires:
  providers: []
  tools:
  - evidence_graph
  - evidence_get
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Circular Relationships
  triggers: кольцевые отношения графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Сохраните направленный тип и временную область каждой дуги; выберите допустимые переходы между типами.

## Проверка

Требуй совместимости типов на всех направленных дугах цикла и общих интервалов. Рассчитай кратчайший цикл для каждого допустимого слоя, исключив искусственные обратные дуги.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Выдай минимальный цикл с ID или ребро, которое нарушает семантику. Разные типы не образуют цикл владения. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
