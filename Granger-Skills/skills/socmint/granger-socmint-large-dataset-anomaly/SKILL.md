---
name: granger-socmint-large-dataset-anomaly
description: Найти аномальный эпизод в большой истории канала с поправкой на сегмент и покрытие.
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
  title: Large Dataset Anomaly Detection
  triggers: аномалия большой выгрузки телеграм
allowed-tools: evidence_get web_read
---

## Вход

Проверьте манифесты, исключите повторные захваты и создайте дневную таблицу по каналам и типам; дни пропуска храните отдельно от нулей.

## Проверка

Индексируй по чату, ключу и UTC, затем сравни календарно сопоставимые страты после дедупликации. Отдельно измеряй доли пересылок, ответов, повторных URL и покрытие.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Покажи исходные строки и контрольное окно. Если всплеск исчезает после дедупа, классифицируй его как изменение сбора. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
