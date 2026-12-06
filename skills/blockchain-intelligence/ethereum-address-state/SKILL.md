---
name: ethereum-address-state
description: "Проверить нативный баланс, признак контракта и высоту обновления публичного Ethereum-адреса."
version: 0.1.0
category: blockchain-intelligence
requires:
  providers: [blockscout]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Проверить нативный баланс, признак контракта и высоту обновления публичного Ethereum-адреса.

## Когда запускать

Используйте, когда известен точный публичный идентификатор и нужен наблюдаемый факт из обозревателя.

## Входные данные

Один checksum-case или нижнего регистра Ethereum mainnet адрес формата 0x и 40 hex-цифр.

## Источники и инструменты

Используйте [официальный контракт API](https://docs.blockscout.com/api-reference/get-address-info) и следуйте по URL из записи для визуальной сверки.

## Порядок исследования

Запросите карточку адреса Ethereum в Blockscout. Сверьте hash ответа, затем проверьте is_contract и block_number_balance_updated_at. Храните coin_balance в исходных единицах wei.

## LLM-assisted research

Модель может предложить вопрос о свежести, единицах измерения и условиях проверки. Проценты уверенности выбирайте после чтения источника.

## Pivoting

Подтверждённую запись можно использовать как основание для `wallet-balance-intelligence` в том же деле. Передайте идентификатор соответствующего типа и исходный ID через `--from-evidence`.

## Проверка совпадений

Отсутствие свежей высоты обновления может объяснять расхождение баланса с RPC. Сравните результаты на одной высоте.

## Ошибки и ограничения

HTTP 404 выдаёт пустой результат. Ошибки подключения, лимиты и изменение формата ответа сохраняются в outcomes.

## Формат результата

Отчёт хранит наблюдение с source=blockscout, ссылкой на публичную карточку и структурированной метаинформацией.

## Пример запуска

```powershell
vibe-osint run ethereum-address-state 0x0000000000000000000000000000000000000000 --case explorer
vibe-osint report explorer --format markdown
```

```json
{"value":"0x0000000000000000000000000000000000000000"}
```

```json
{"outcomes":[{"provider":"blockscout","state":"ok"}]}
```
