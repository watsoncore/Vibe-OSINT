---
name: granger-contradiction-mapping
description: Разложить карту конфликтов по определениям, времени и линиям происхождения для точечной проверки.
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
  title: Contradiction Mapping
  triggers: карта противоречий данных
---

## Вход

Сделайте таблицу утверждений с normalized subject, predicate, value, units, window, scope, polarity и locator.

## Проверка

Сгруппируй атомарные утверждения по объекту, предикату и пересечению окон. Сверь единицы, область и линию происхождения. Проверь конфликт, который реально меняет вывод.

## Вычисления и источники

Индекс, агрегаты и проверки ключей исполняй в Python/SQLite или подходящем вычислительном инструменте. [Справка](https://www.w3.org/TR/prov-dm/).

## Вывод

Храни оба локатора и проверку совместности. Если причина — определение или ревизия, укажи это отдельно. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
