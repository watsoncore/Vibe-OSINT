---
name: granger-multi-hop-transaction-analysis
description: Проверить многошаговый маршрут актива и локализовать звенья, которые остаются гипотезами.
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
  title: Multi-Hop Transaction Analysis
  triggers: многошаговый анализ транзакций
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Храните сеть, блок, точный индекс, исполнение, актив, отправителя и получателя. Задайте временную и ветвящуюся границу.

## Проверка

Проверь транзит outpoint в UTXO; в account-based покажи все конкурирующие притоки и расход. Обрежь ветвление на потере идентификатора или покрытия.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Подтверди наблюдаемые переходы поштучно. Сходство сумм или FIFO остаётся эвристикой. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
