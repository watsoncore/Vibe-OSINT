---
name: granger-asset-movement-reconstruction
description: Восстановить наблюдаемые входы, выходы и изменение остатка актива по периодам и адресным
  ролям.
version: 1.1.0
category: blockchain
implementation: methodological
requires:
  providers: []
  tools:
  - blockchain_gansar
  - evidence_get
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Asset Movement Reconstruction
  triggers: реконструкция движения актива
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Запишите исходный state, network+contract, сырые величины, роли и покрытие. Учтите комиссии в нативном активе.

## Проверка

Посчитай opening + входы − выходы − комиссии ± корректировки программно в базовых единицах. Отдельно классифицируй mint/burn, wraps и пропущенные части истории.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Сохрани точный residual и окно. Одинаковый остаток не устанавливает единственный маршрут средств. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
