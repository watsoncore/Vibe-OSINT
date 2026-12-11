---
name: granger-repeated-subgraph-detection
description: Найти повторные локальные мотивы с учётом ролей, зависимости повторов и частоты случайного
  появления.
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
  title: Repeated Subgraph Detection
  triggers: повторяющиеся подграфы
allowed-tools: evidence_graph evidence_get
---

## Вход

Задайте типы и направление рёбер, временную терпимость и размер мотива. Сохраните ключи и дедупликацию.

## Проверка

Канонизируй типизированный мотив по ролям и направлению; считай неперекрывающиеся экземпляры и сравни с нулевой моделью. Проверь общий сервис или отчёт-источник.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Покажи независимые повторы и ключи входных рёбер. Изоморфизм формы не определяет общий источник. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
