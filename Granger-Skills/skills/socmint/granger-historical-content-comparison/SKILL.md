---
name: granger-historical-content-comparison
description: Реконструировать изменение материала между датированными снимками с учётом архивного охвата.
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
  title: Historical Content Comparison
  triggers: историческое сравнение контента
allowed-tools: evidence_get web_read
---

## Вход

Сохраните URL оригинала, захват архива, время события, заголовок и наличие динамических фрагментов.

## Проверка

Сравни основной контент по якорям. Исключи несовместимые локали, редиректы и сломанные захваты. Выбери последний полный снимок до и первый пригодный после.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Покажи датированный интервал и оба адреса. Дата захвата задаёт границу, причина правки остаётся открытой. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
