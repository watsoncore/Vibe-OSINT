---
name: granger-socmint-contradiction-detection
description: Отличить несовместимые публичные утверждения от расхождений периода, определения и источника.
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
  title: Contradiction Detection
  triggers: противоречия публичных утверждений
allowed-tools: evidence_get web_read
---

## Вход

Разбейте материал на атомарные утверждения с объектом, предикатом, диапазоном, полярностью и свидетелем.

## Проверка

Разложи цитаты на объект, предикат, полярность, период, область и единицу. Сначала проверь, могут ли обе быть истинны при одинаковых определениях.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Оставь две цитаты с ID и одно условие, которое разрешит истинный конфликт. Сниппет без контекста не решает спор. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
