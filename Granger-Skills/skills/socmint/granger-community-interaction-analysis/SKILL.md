---
name: granger-community-interaction-analysis
description: Выявить устойчивые взаимодействия публичных сообществ с поправкой на объём и видимость.
version: 1.1.0
category: socmint
implementation: methodological
requires:
  providers: []
  tools:
  - evidence_get
  - web_read
  env: []
inputs:
- subject
outputs:
- evidence
- limitations
metadata:
  title: Community Interaction Analysis
  triggers: взаимодействие сообществ
allowed-tools: evidence_get web_read
---

## Вход

Нормируйте ключи сообществ; отделите reply, цитаты, ссылки и репосты по типам и сохраните ID эпизода.

## Проверка

Сравни направленные частоты на число наблюдаемых публикаций; контроль — пересчёт без крупнейшего события и при равном охвате каналов.

## Вычисления и источники

Опоры в Hermione: evidence_get, web_read. Для подсчётов, дедупликации и времени используй локальный SQL/Python. До сверки сырого ключа не объединяй записи. [Справка](https://telegram.org/blog/export-and-more).

## Вывод

Покажи числитель и знаменатель, устойчивые направления и эпизод, который определяет вывод. Сошлись на исходных ID. При нехватке данных верни пробел; список находок может быть пустым.
