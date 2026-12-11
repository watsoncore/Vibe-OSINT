---
name: granger-multi-layer-graph-analysis
description: Сопоставить разные слои графа с сохранением отдельных сущностей и типов связей.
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
  title: Multi-Layer Graph Analysis
  triggers: многослойный анализ графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Выделите слои по типу отношений и сети, храните namespace узлов. Для межслойной связи требуйте проверяемый ключ.

## Проверка

Считай метрики по слоям отдельно. Склеивай только проверенные namespace-ключи; сравни эффект объединения и удаления проверяемого слоя.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Покажи вклад каждого слоя и неподтверждённые склейки. Совпавшее имя остаётся кандидатом, транзитивность требует заданной семантики. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
