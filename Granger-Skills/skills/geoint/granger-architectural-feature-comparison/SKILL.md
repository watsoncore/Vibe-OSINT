---
name: granger-architectural-feature-comparison
description: Сверить публичные сооружения по конструктивным модулям, перестройкам и соседнему контексту.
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
  title: Architectural Feature Comparison
  triggers: архитектурное сравнение объектов
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Разметьте этажи, ритм пролётов, торцевые элементы и этап реконструкции; привяжите признаки к позициям пикселей.

## Проверка

Сравни топологию, отношение пролётов, положение торца и угловой детали в одном периоде. Затем проверь другой фасад и типовой проект.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Покажи сочетание признаков и исключающую опору. Если реконструкция неизвестна, не переносись между эпохами. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
