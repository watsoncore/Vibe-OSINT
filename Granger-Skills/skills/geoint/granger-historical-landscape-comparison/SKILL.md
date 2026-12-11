---
name: granger-historical-landscape-comparison
description: Ограничить период изменения публичного ландшафта по совмещённым картам и датированным снимкам.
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
  title: Historical Landscape Comparison
  triggers: историческая сверка ландшафта
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Сохраните дату съёмки и публикации, границы растра, точность старой карты, сезон и контрольные ориентиры.

## Проверка

Совмести карты на неизменных опорах, оцени остаточную ошибку. Различай генерализацию, сезон и истинное изменение. Проверь крайние пригодные сцены до и после.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Верни интервал, точность границы и опоры. Дата захвата не устанавливает точный день изменения. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
