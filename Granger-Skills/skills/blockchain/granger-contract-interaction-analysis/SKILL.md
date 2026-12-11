---
name: granger-contract-interaction-analysis
description: Определить вызов публичного контракта и какие наблюдаемые эффекты исполнились.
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
  title: Contract Interaction Analysis
  triggers: исполнение вызова контракта
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Сохраните callee, selector или opcode, receipt, адреса эмитентов и высоту. Для proxy привяжите implementation к высоте вызова.

## Проверка

Привяжи ABI и реализацию proxy к блоку, затем сопоставь calldata, receipt, адрес эмитента и изменение состояния. Учитывай revert и fallback.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Подтверди эффект, который наблюдаем по статусу и событию. Совпадение selector само по себе не подтверждает исполнение. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
