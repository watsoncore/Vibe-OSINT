---
name: granger-telegram-export-analysis
description: Восстановить структуру выгрузки Telegram и отделить эпизоды от пропусков экспорта.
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
  title: Telegram Export Analysis
  triggers: анализ выгрузки телеграм
allowed-tools: evidence_get web_read
---

## Вход

Выгрузки JSON/HTML Telegram Desktop, CSV/HTML/JSON/TXT FunStat или выдержка с фильтром. Сохрани чат, ID, reply, forward_origin, версии и время с зоной.

## Проверка

Сведи точный ключ чат+ID, сравни пересечения страниц и манифесты. Для ответа проверь родителя в том же чате. Пересылку связывай по forward_origin; ищи копии одной редакции до подсчётов. Для FunStat зафиксируй фактические колонки и фильтр.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Повторы с одинаковым ключом, версией и текстом проверь через duplicates либо эквивалентный SQL. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Отдельно перечисли неразрешимые ссылки, повторные строки и уникальные оригиналы. Пробел в ID или текстовый фильтр не устанавливает удаление. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
