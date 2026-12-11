---
name: granger-satellite-imagery-analysis
description: Различить устойчивое изменение поверхности и артефакт сенсора на сравнимых спутниковых сценах.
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
  title: Satellite Imagery Analysis
  triggers: сопоставление спутниковых сцен
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Сохраните STAC ID, sensing time, разрешение, CRS, маски облачности и состав каналов. Выберите общую область пригодных пикселей.

## Проверка

Выровняй сцены по устойчивым опорам; сравни пригодное пересечение масок, одинаковые каналы, сезон и разрешение. Измерь остаточное смещение и повтори на альтернативной дате.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Веди журнал scene ID и даты съёмки. Не классифицируй облачную или затенённую область как изменение поверхности. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
