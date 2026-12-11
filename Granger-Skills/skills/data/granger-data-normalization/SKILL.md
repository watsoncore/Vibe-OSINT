---
name: granger-data-normalization
description: Унифицировать значения для сравнения и сохранить полностью прослеживаемые преобразования.
version: 1.1.0
category: data
implementation: methodological
requires:
  providers: []
  tools: []
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Data Normalization
  triggers: нормализация исследовательских данных
---

## Вход

Добавьте row_id, raw_value, observed_type, parser_version и ссылку на единицы источника.

## Проверка

Введи пары raw/canonical и версию правила. Проверь коллизии many-to-one программно по namespace, Unicode, зоне, масштабу и пустоте.

## Вычисления и источники

Индекс, агрегаты и проверки ключей исполняй в Python/SQLite или подходящем вычислительном инструменте. [Справка](https://www.w3.org/TR/prov-dm/).

## Вывод

Выведи обратимый маппинг или локатор оригинала. Не сливай лексически разные ID без проверки их семантики. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
