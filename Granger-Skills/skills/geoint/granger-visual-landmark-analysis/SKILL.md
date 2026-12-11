---
name: granger-visual-landmark-analysis
description: Сопоставить публичный ориентир по устойчивой геометрии, взаимным положениям и нескольким
  эпохам.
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
  title: Visual Landmark Analysis
  triggers: сверка визуального ориентира
allowed-tools: visual_geoint geoint_research map_panoramax
---

## Вход

Разметьте область кадра, фотометаданные и минимум два фиксированных элемента с положением и порядком.

## Проверка

Выбери две устойчивые опоры с разным происхождением. Сравни угловой порядок, число опор, ориентацию и перекрытия на двух ракурсах.

## Вычисления и источники

Опоры в Hermione: visual_geoint, geoint_research, map_panoramax. Для измерений используй геометрию, DEM или детерминированный расчёт. Без доступных пикселей отмечай предел. [Справка](https://docs.panoramax.fr/backend/api/).

## Вывод

Назови допустимую сцену или ближайшего двойника и различающий признак. Координата эталонной камеры не определяет исходную. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
