---
name: granger-geographic-hypothesis-verification
description: Проверить заявленное место публичной сцены тестами на исключение и определить точность итоговой
  геометрии.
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
  title: Geographic Hypothesis Verification
  triggers: проверка географических гипотез
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Задайте альтернативные области и заранее выпишите предсказание для каждого кадра или картографического измерения.

## Проверка

Начиная с сильнейшего конкурента, воспроизведи ориентир и порядок устойчивых деталей для нужной эпохи. Используй MapLibre и Panoramax для независимого ракурса только при достаточном покрытии.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Для кандидата дай выдержал, исключён или непроверяем и почему. Отрицательный поиск сам по себе не исключает координату. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
