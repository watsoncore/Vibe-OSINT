---
name: granger-graph-contradiction-analysis
description: Найти несовместимые утверждения о связях после учёта направления, времени и тождества узлов.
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
  title: Graph Contradiction Analysis
  triggers: противоречия рёбер графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Выделите ключ сущности, отношение, интервалы и полярность. Атрибуты держите отдельно от рёбер.

## Проверка

Проверь взаимоисключающие типы, полярность, тождество и окна. Сначала исключи совместное владение, смену роли, общий псевдоним или множественные записи.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Покажи конфликтующие ID и пересечение интервалов. Отсутствие ребра вне наблюдаемого охвата не доказывает отрицание. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
