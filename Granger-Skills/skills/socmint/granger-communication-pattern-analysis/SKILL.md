---
name: granger-communication-pattern-analysis
description: Найти смену схемы коммуникации по наблюдаемым типам сообщений и задержкам.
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
  title: Communication Pattern Analysis
  triggers: паттерны коммуникации сообщества
allowed-tools: evidence_get web_read
---

## Вход

Обозначьте роли по доступным данным, зафиксируйте тип сообщения, reply ID, время, принадлежность к объявлению и состояние родительской строки.

## Проверка

Сгруппируй переходы по типу ветки и роли. Сравни задержки только для разрешённых reply ID и известных окон.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Покажи переход, его контрольный тип ветки и влияние пропущенных reply. Агрегат не описывает намерения участника. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
