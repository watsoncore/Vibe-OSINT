---
name: granger-centrality-analysis
description: Измерить разные формы центральности и отличить влияние от артефакта степени или источника.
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
  title: Centrality Analysis
  triggers: центральность узлов графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Определите смысл направления, величины веса и превращение веса в длину. Зафиксируйте изоляты и компоненты.

## Проверка

Задай проекцию и смысл веса, затем рассчитай степень и betweenness отдельно. Проверь ранг после удаления одного слоя, служебных узлов или дублей.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Укажи метрику, параметры и пути. Разный ранг по разным метрикам требует интерпретации, а не среднего. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
