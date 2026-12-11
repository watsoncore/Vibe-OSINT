---
name: granger-public-landmark-evidence-fusion
description: Объединить независимые визуальные, картографические и исторические свидетельства о публичном
  ориентире.
version: 1.1.0
category: geoint
implementation: methodological
requires:
  providers: []
  tools:
  - visual_geoint
  - geoint_research
  - map_panoramax
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Public Landmark Evidence Fusion
  triggers: объединение геодоказательств
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Раздели точку объекта, footprint, координату и направление камеры, высоту ячейки DEM и максимум вершины. Для каждой опоры нужны дата, единица и метод.

## Проверка

Для каждой записи назови роль геометрии, дату, метод и первоисточник. Сравни одну и ту же величину на сопоставимых точках, попарные различия пересчитай инструментом. Затем проверь, что каждая линия прямо проверяет заявленный вывод.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Разницу отсчётов одной DEM проверь через integer_difference или decimal_difference. Сохрани обе координаты и ID. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Покажи, какие источники поддерживают объект, высоту или камеру. Без точки съёмки и направления камера остаётся неизвестной. Геометрии разных ролей не усредняй. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
