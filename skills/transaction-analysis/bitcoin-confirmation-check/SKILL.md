---
name: bitcoin-confirmation-check
description: "Проверить, наблюдает ли Esplora публичную Bitcoin-транзакцию в блоке, и сохранить ссылку на блок."
version: 0.1.0
category: transaction-analysis
requires:
  providers: [blockstream-esplora]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Проверить, наблюдает ли Esplora публичную Bitcoin-транзакцию в блоке, и сохранить ссылку на блок.

## Когда запускать

Используйте, когда известен точный публичный идентификатор и нужен наблюдаемый факт из обозревателя.

## Входные данные

Один Bitcoin mainnet txid из 64 hex-цифр.

## Источники и инструменты

Используйте [официальный контракт API](https://github.com/Blockstream/esplora/blob/master/API.md) и следуйте по URL из записи для визуальной сверки.

## Порядок исследования

Вызовите endpoint tx status по txid. При confirmed проверьте block_hash, block_height и block_time. Запишите ребро included-in и проверьте страницу блока при важном выводе.

## LLM-assisted research

Модель может предложить вопрос о свежести, единицах измерения и условиях проверки. Проценты уверенности выбирайте после чтения источника.

## Pivoting

Подтверждённую запись можно использовать как основание для `bitcoin-transaction-history` в том же деле. Передайте идентификатор соответствующего типа и исходный ID через `--from-evidence`.

## Проверка совпадений

Наблюдаемое включение может измениться при реорганизации. Для оценки окончательности пригодится высота текущей вершины.

## Ошибки и ограничения

HTTP 404 выдаёт пустой результат. Ошибки подключения, лимиты и изменение формата ответа сохраняются в outcomes.

## Формат результата

Отчёт хранит наблюдение с source=blockstream-esplora, ссылкой на публичную карточку и структурированной метаинформацией.

## Пример запуска

```powershell
vibe-osint run bitcoin-confirmation-check 4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b --case explorer
vibe-osint report explorer --format markdown
```

```json
{"value":"4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b"}
```

```json
{"outcomes":[{"provider":"blockstream-esplora","state":"ok"}]}
```
