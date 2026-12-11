---
name: granger-environmental-feature-analysis
description: Проверить, является ли видимая природная граница устойчивой особенностью либо эффектом погоды
  и сезона.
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
  title: Environmental Feature Analysis
  triggers: природные признаки местности
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Разложите признаки на рельеф, растительность, воду и временную погоду. Сохраните координатную опору и время съёмки.

## Проверка

Отдельно сравни устойчивый рельеф, водную границу и сезонный цвет. Возьми сопоставимые даты и контрольный участок; проверь снег, прилив, облачность и срок снимка.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Покажи устойчивые и погодные признаки отдельно. Не выводи фактическую погоду из климатической нормы. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
