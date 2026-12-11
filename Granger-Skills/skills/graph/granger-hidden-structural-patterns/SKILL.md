---
name: granger-hidden-structural-patterns
description: Выделить структуру графа, которая сохраняется после поправки на степени и источники наблюдений.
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
  title: Hidden Structural Patterns
  triggers: скрытые структуры графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Нормируйте типы узлов, мульти-рёбра и единицы веса. Зафиксируйте размер окна, слой и критерий поиска.

## Проверка

Зафиксируй мотив, слой и критерий поиска. Сравни с рандомизированным графом с сохранением степеней и проверь на отложенном срезе, исключив крупнейший источник.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Отдели устойчивую структуру от артефакта импорта. Сохрани число попыток, seed и исключённые типы. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
