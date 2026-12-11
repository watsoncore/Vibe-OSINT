---
name: granger-geographic-hypothesis-generation
description: Построить несколько географических гипотез для публичного объекта из независимых групп признаков.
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
  title: Geographic Hypothesis Generation
  triggers: построение географических гипотез
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Разбейте наблюдения кадра на геометрию, среду, топонимику и геометаданные, запишите дату и степень обрезки.

## Проверка

Из независимых семейств признаков образуй несколько публичных районов/ориентиров. Для каждого заранее назови редкую геометрическую или историческую деталь, которая отличит его от ближайшего двойника.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Ранжируй кандидатов по проверяемости и приведи следующий различающий тест, без точности координат сверх наблюдений. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
