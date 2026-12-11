---
name: granger-conversation-structure-analysis
description: Восстановить перенос обсуждения между ветками по reply-связям и отличить его от повторной
  публикации.
version: 1.1.0
category: socmint
implementation: methodological
requires:
  providers: []
  tools:
  - evidence_get
  - web_read
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Conversation Structure Analysis
  triggers: структура веток разговора
allowed-tools: evidence_get web_read
---

## Вход

Постройте вершины по составному ключу чат плюс ID; пометьте системные строки и неразрешимые ссылки.

## Проверка

Проверь, что у рёбер ответов есть родитель в namespace исходного чата. Храни явную кросс-ссылку и совпадение темы отдельными признаками; ищи корни, глубину и разрывы программно.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Верни корень и минимальный путь к новому обсуждению. Если родитель отсутствует, ветка остаётся обрезанной. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
