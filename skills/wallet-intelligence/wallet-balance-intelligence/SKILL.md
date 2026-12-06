---
name: wallet-balance-intelligence
description: "Сверить суммы баланса, которые штатный анализатор Gansar сохранил по выбранной сети."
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

Сверить суммы баланса, которые штатный анализатор Gansar сохранил по выбранной сети.

## Когда запускать

Проверяйте баланс отдельно от объёма исторических транзакций и токенового портфеля.

## Входные данные

Публичный адрес, код сети, бюджет транзакций и параметры страницы.

## Источники и инструменты

Используйте [документацию Gansar Agent API](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md) и `gansar_investigate_address`, затем `gansar_investigation_section` с секцией `balances`. Проверьте ссылку обозревателя, возвращённую для конкретной записи.

## Порядок исследования

Возьмите строки balance, проверьте поля asset и amount и отметьте источники с частичным покрытием.

## LLM-assisted research

Передайте модели ID источников и сформулируйте проверочный вопрос о результате задачи «Баланс адреса по активам». Для утверждения используйте адрес, дату и содержание записи из указанного источника.

## Pivoting

После сверки запустите `wallet-token-inventory` в том же деле. Передайте ID основания через `--from-evidence`, если новый запрос опирается на конкретную находку.

## Проверка совпадений

Несколько активов могут использовать одинаковый тикер. Сверьте сеть и адрес контракта в разделе holdings.

## Ошибки и ограничения

Состояние partial сохраняет неполные наблюдения. HTTP 429 означает занятые слоты сбора. Для задачи «Баланс адреса по активам» оцените покрытие соответствующего источника перед выводом.

## Формат результата

Результат включает тип наблюдения, ссылку на источник, состояния провайдеров и связанный публичный идентификатор. Пагинация относится к одному снимку.

## Пример запуска

```powershell
vibe-osint run wallet-balance-intelligence 0x0000000000000000000000000000000000000000 --case public-chain --chain eth --limit 5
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
