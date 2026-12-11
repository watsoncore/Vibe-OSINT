---
name: granger-spatial-contradiction-detection
description: Найти геометрически невозможные сочетания точки, направления, высоты и наблюдаемого порядка
  объектов.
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
  title: Spatial Contradiction Detection
  triggers: пространственные противоречия
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Обозначьте CRS, порядок осей, единицы, вертикальный датум и роль координаты в каждой записи.

## Проверка

Приведи координаты к одной системе и явно запиши порядок осей. Проверь угловой порядок и видимость в разумном диапазоне погрешности; зеркальный кадр и относительный bearing проверяй отдельными вариантами.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Назови несовместимость только если она сохраняется во всём диапазоне. Сохрани исходные и проверенные координаты. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
