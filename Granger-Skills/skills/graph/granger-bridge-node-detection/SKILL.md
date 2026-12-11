---
name: granger-bridge-node-detection
description: Проверить, действительно ли удаление узла разрывает наблюдаемые связи между частями графа.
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
  title: Bridge Node Detection
  triggers: выявление мостового узла
allowed-tools: evidence_graph evidence_get
---

## Вход

Подготовьте идентификаторы рёбер и связи между типами. Запишите, выбрана ли направленная, слабая или неориентированная связность.

## Проверка

При выбранном направлении удали узел в копии графа, сравни компоненты и достижимость пар. Проверь обходной путь на том же слое и в том же окне.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Покажи пары, которые потеряли связь, и покрытие. Обход из другого слоя сохраняется отдельным наблюдением. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
