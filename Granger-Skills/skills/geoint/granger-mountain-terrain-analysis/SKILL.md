---
name: granger-mountain-terrain-analysis
description: Проверить горный силуэт по порядку вершин, относительным углам и профилю видимости.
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
  title: Mountain and Terrain Analysis
  triggers: проверка горного силуэта
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Оцените поле зрения и наклон. Для каждого DEM запишите горизонтальную сетку, вертикальный датум и разрешение.

## Проверка

Разметь вершины, седловины и их порядок. Для нескольких наблюдательных зон сравни DEM-профили видимости на общей системе высот, вариации азимута и FOV. Проверь отложенную опору и зеркальное изображение.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Выдай интервал направления или район, если имеющиеся профили совместимы с несколькими вариантами. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
