---
name: granger-evidence-graph-validation
description: Проверить типы, направления и ссылки происхождения у критичных рёбер доказательного графа.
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
  title: Evidence Graph Validation
  triggers: валидация доказательного графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Экспортируйте список рёбер или прочитайте evidence_graph постранично. Отметьте наблюдаемые, вычисленные и предположенные дуги.

## Проверка

Выбери дуги, от которых зависит вывод. Через evidence_get проверь ID, направление, тип и время. Расчётные дуги разверни до входных рёбер и правила; неподтверждённые вынеси отдельно.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Отметь неподтверждённое или противоречивое ребро и источник конфликта. Раскладка графа не является основанием. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
