---
name: wallet-activity-timeline
description: "Построить хронологию активности по первой и последней датам, интервалам простоя и группам операций."
version: 0.1.0
category: wallet-intelligence
requires:
  providers: [gansar-agent-api]
  tools: [vibe-osint]
  env: []
inputs: [value, chain, max_transactions, limit, offset]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Построить хронологию активности по первой и последней датам, интервалам простоя и группам операций.

## Когда запускать

Нужно проверить границы доступных наблюдений по адресу и найти интервалы для ручной сверки.

## Входные данные

Публичный адрес, код сети, бюджет транзакций и параметры страницы.

## Источники и инструменты

Используйте [документацию Gansar Agent API](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md) и `gansar_investigate_address`, затем `gansar_investigation_section` с секцией `timeline`. Проверьте ссылку обозревателя, возвращённую для конкретной записи.

## Порядок исследования

Сравните first_activity и last_activity, изучите inactivity_periods и bursts, проверьте покрытие исходных транзакций.

## LLM-assisted research

Передайте модели ID источников и сформулируйте проверочный вопрос о результате задачи «Хронология активности адреса». Для утверждения используйте адрес, дату и содержание записи из указанного источника.

## Pivoting

После сверки запустите `transaction-flow-research` в том же деле. Передайте ID основания через `--from-evidence`, если новый запрос опирается на конкретную находку.

## Проверка совпадений

Отсутствие событий между двумя наблюдениями может объясняться глубиной выгрузки.

## Ошибки и ограничения

Состояние partial сохраняет неполные наблюдения. HTTP 429 означает занятые слоты сбора. Для задачи «Хронология активности адреса» оцените покрытие соответствующего источника перед выводом.

## Формат результата

Результат включает тип наблюдения, ссылку на источник, состояния провайдеров и связанный публичный идентификатор. Пагинация относится к одному снимку.

## Пример запуска

```powershell
vibe-osint run wallet-activity-timeline 0x0000000000000000000000000000000000000000 --case public-chain --chain eth --limit 5
vibe-osint report public-chain --format markdown
```

```json
{
  "value": "0x0000000000000000000000000000000000000000",
  "chain": "eth",
  "max_transactions": 20,
  "limit": 5,
  "offset": 0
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
