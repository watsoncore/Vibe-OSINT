---
name: granger-coordinated-activity-detection
description: Выявить повторяемую синхронизацию публичных публикаций организаций и проверить обычные причины
  совпадений.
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
  title: Coordinated Activity Detection
  triggers: синхронизация публичных публикаций
allowed-tools: evidence_get web_read
---

## Вход

Выберите окна и пороги до анализа. Сопоставьте время в UTC, группы оригинал–копия и каналы с достаточным покрытием.

## Проверка

До подсчёта задай допустимый лаг, группы времени и контрольные дни. Считай эпизоды, вычти один общий первоисточник, сравни с контрольной синхронностью и отложенным событием.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Запиши устойчивый сигнал и календарную альтернативу. Синхронность сама по себе не подтверждает согласование. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
