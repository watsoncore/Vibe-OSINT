---
name: granger-cross-source-content-comparison
description: Сопоставить две опубликованные версии и локализовать изменения фактов, структуры и редакции.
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
  title: Cross-Source Content Comparison
  triggers: сопоставление содержимого источников
allowed-tools: evidence_get web_read
---

## Вход

Сохраните обе версии и их хеши, сопоставьте язык, дату, полный текст и редакционную роль.

## Проверка

Выровняй версии по абзацам и локаторам. Сверь числа, отрицания, единицы и атрибуцию; маркируй перемещение отдельно от новой редакции.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Выдай пару цитат, тип изменения и влияние на утверждение. Проверь перевод и полноту обеих версий. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
