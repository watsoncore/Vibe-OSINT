---
name: granger-nft-lifecycle-analysis
description: Реконструировать жизненный цикл NFT с отдельными событиями выпуска, передачи, листинга и
  продажи.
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
  title: NFT Lifecycle Analysis
  triggers: жизненный цикл nft
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Фиксируйте сеть, коллекцию, token ID или TON item, стандарт, текущий owner по состоянию и время metadata.

## Проверка

Отдели NFT item/коллекцию и current owner на блоке от истории. Ищи наблюдаемую цепочку mint→transfer→burn и независимый settlement для продажи; проверь custody и возврат.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Храни листинг и transfer отдельно от продажи. Отсутствие оплаты при неполном покрытии оставляет исход открытым. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
