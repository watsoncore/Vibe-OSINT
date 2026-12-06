---
name: ethereum-token-supply
description: "Сверить тип, базовые единицы предложения и число проиндексированных держателей токена Ethereum."
version: 0.1.0
category: token-intelligence
requires:
  providers: [blockscout]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Сверить тип, базовые единицы предложения и число проиндексированных держателей токена Ethereum.

## Когда запускать

Используйте, когда известен точный публичный идентификатор и нужен наблюдаемый факт из обозревателя.

## Входные данные

Один checksum-case или нижнего регистра Ethereum mainnet адрес формата 0x и 40 hex-цифр.

## Источники и инструменты

Используйте [официальный контракт API](https://docs.blockscout.com/api-reference/get-token-info) и следуйте по URL из записи для визуальной сверки.

## Порядок исследования

Запросите token info по точному контракту. Сверьте address_hash и type, затем прочитайте total_supply, decimals и holders_count. При вычислении суммы делите целое число на 10 в степени decimals.

## LLM-assisted research

Модель может предложить вопрос о свежести, единицах измерения и условиях проверки. Проценты уверенности выбирайте после чтения источника.

## Pivoting

Подтверждённую запись можно использовать как основание для `verified-contract-intelligence` в том же деле. Передайте идентификатор соответствующего типа и исходный ID через `--from-evidence`.

## Проверка совпадений

Символ может совпадать у разных токенов. Контракт и сеть имеют приоритет над названием.

## Ошибки и ограничения

HTTP 404 выдаёт пустой результат. Ошибки подключения, лимиты и изменение формата ответа сохраняются в outcomes.

## Формат результата

Отчёт хранит наблюдение с source=blockscout, ссылкой на публичную карточку и структурированной метаинформацией.

## Пример запуска

```powershell
vibe-osint run ethereum-token-supply 0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2 --case explorer
vibe-osint report explorer --format markdown
```

```json
{"value":"0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}
```

```json
{"outcomes":[{"provider":"blockscout","state":"ok"}]}
```
