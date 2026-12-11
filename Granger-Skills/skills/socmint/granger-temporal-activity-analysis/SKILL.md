---
name: granger-temporal-activity-analysis
description: Обнаружить изменение расписания публикаций с контролем часового пояса, выходных и неполных
  дат.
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
  title: Temporal Activity Analysis
  triggers: временная активность канала
allowed-tools: evidence_get web_read
---

## Вход

Проверьте часовой пояс, переход DST, календарь и наличие полных дней. Сохраните событие и дату получения раздельно.

## Проверка

Приведи время к UTC и локальным часам отдельно, раздели день недели и DST. Неполные дни исключи или учти экспозицию до теста смены режима.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Укажи изменение и контрольный интервал. Расписание канала не локализует автора. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
