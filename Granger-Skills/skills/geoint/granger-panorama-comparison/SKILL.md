---
name: granger-panorama-comparison
description: Сверить публичный кадр с лицензированной панорамой по нескольким управляемым ракурсам.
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
  title: Panorama Comparison
  triggers: сверка ракурсов панорамы
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Сохраните frame ID, время, координату камеры, ориентацию и её тип. В GEOINT Browser Agent прочитайте street_get_metadata после street_open.

## Проверка

Сохрани идентичность кадра и систему bearing из street_get_metadata. После street_open сравни два угла через street_rotate, street_set_fov и street_observe; при доступном соседе проверь параллакс.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Приведи frame ID, время, FOV и систему угла. panorama_view даёт относительный bearing. Не угадывай компасный курс при отсутствии метаданных. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
