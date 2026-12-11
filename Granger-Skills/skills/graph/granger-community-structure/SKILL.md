---
name: granger-community-structure
description: Проверить устойчивость сообществ графа к периоду, направлению и выбору алгоритма.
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
  title: Community Structure
  triggers: структура сообществ графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Зафиксируйте проекцию, направление, окно и правило весов; удалите только доказанные повторы одного ребра.

## Проверка

Зафиксируй проекцию и семантику веса. Рассчитай сообщества с seed, проверь перекрытие при иных окнах и resolution, сравни внутригрупповые связи с нулевой моделью.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Покажи устойчивые группы и узлы с неоднозначным членством. Визуальный кластер Graph 3.1 не заменяет расчёт. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
