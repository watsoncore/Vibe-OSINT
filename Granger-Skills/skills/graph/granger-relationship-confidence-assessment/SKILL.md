---
name: granger-relationship-confidence-assessment
description: Оценить силу связи по точному источнику, независимости, свежести и альтернативному объяснению.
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
  title: Relationship Confidence Assessment
  triggers: достоверность связи графа
allowed-tools: evidence_graph evidence_get
---

## Вход

Постройте карточку дуги с типом, направлением, идентификаторами, датой и линией происхождения.

## Проверка

Сверь точный ключ, прямоту утверждения, время и независимость первоисточника. Гипотезу проверь записью, не участвовавшей в построении ребра.

## Вычисления и источники

Опоры в Hermione: evidence_graph, evidence_get. Для обходов и метрик используй локальный код, NetworkX либо доступный MCP расчёта. Не выводи метрику по раскладке. [Справка](https://networkx.org/documentation/stable/reference/algorithms/index.html).

## Вывод

Сохрани статус и его причину. Перепечатки общего поставщика образуют одну линию. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
