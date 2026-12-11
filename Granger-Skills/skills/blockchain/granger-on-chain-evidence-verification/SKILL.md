---
name: granger-on-chain-evidence-verification
description: Проверить ончейн-утверждение по канонической записи, статусу и независимому по происхождению
  источнику.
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
  title: On-Chain Evidence Verification
  triggers: верификация ончейн свидетельств
allowed-tools: blockchain_gansar evidence_get
---

## Вход

Запишите chain ID, транзакцию, блок, индекс события и источник происхождения. Отделите индексатор от RPC и Gansar projection.

## Проверка

Сверь chain ID, block hash, txid и индекс нужного события с каноническим receipt/RPC. Затем сравни независимое происхождение индексатора, высоту и свежесть.

## Вычисления и источники

Опоры в Hermione: blockchain_gansar, evidence_get. Для сумм и порядка используй точные исходные числа, индексы и программный расчёт. [Справка](https://github.com/watsoncore/Gansar/blob/9bcd9e64340140a62d671db0e8d3e21d4eeee67d/docs/AGENT_API.md).

## Вывод

Сохрани первичные ответы и статус на высоте. Наличие хеша не доказывает заявленное исполнение. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
