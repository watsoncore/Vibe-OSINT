---
name: transaction-flow-research
description: "Разобрать направленность недавних транзакций Gansar с фильтрами сети, актива и направления."
version: 0.1.0
category: transaction-analysis
requires:
  providers: [gansar-agent-api]
  tools: [vibe-osint]
  env: []
inputs: [value, chain, max_transactions, limit, offset, direction, asset]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Разобрать направленность недавних транзакций Gansar с фильтрами сети, актива и направления.

## Когда запускать

Нужна выборка входящих, исходящих или внутренних событий в одном снимке адреса.

## Входные данные

Публичный адрес, код сети, бюджет транзакций и параметры страницы.

## Источники и инструменты

Используйте [документацию Gansar Agent API](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md) и `gansar_investigate_address`, затем `gansar_investigation_section` с секцией `transactions`. Проверьте ссылку обозревателя, возвращённую для конкретной записи.

## Порядок исследования

Сверьте from_address и to_address. Для пагинации используйте next_offset и тот же ID снимка.

## LLM-assisted research

Передайте модели ID источников и сформулируйте проверочный вопрос о результате задачи «Фильтр входящих и исходящих транзакций». Для утверждения используйте адрес, дату и содержание записи из указанного источника.

## Pivoting

После сверки запустите `wallet-counterparty-analysis` в том же деле. Передайте ID основания через `--from-evidence`, если новый запрос опирается на конкретную находку.

## Проверка совпадений

У UTXO-сетей сдача может возвращаться на адрес, поэтому направление сверяйте по входам и выходам обозревателя.

## Ошибки и ограничения

Состояние partial сохраняет неполные наблюдения. HTTP 429 означает занятые слоты сбора. Для задачи «Фильтр входящих и исходящих транзакций» оцените покрытие соответствующего источника перед выводом.

## Формат результата

Результат включает тип наблюдения, ссылку на источник, состояния провайдеров и связанный публичный идентификатор. Пагинация относится к одному снимку.

## Пример запуска

```powershell
vibe-osint run transaction-flow-research 0x0000000000000000000000000000000000000000 --case public-chain --chain eth --limit 5 --direction in --asset ETH
vibe-osint report public-chain --format markdown
```

```json
{
  "value": "0x0000000000000000000000000000000000000000",
  "chain": "eth",
  "max_transactions": 20,
  "limit": 5,
  "offset": 0,
  "direction": "in",
  "asset": "ETH"
}
```

Проекция результата в случае неполного покрытия провайдера.

```json
{
  "entity": {
    "type": "chain-address",
    "value": "eth:0x0000000000000000000000000000000000000000"
  },
  "outcomes": [
    {
      "provider": "gansar-agent-api",
      "state": "partial"
    }
  ]
}
```
