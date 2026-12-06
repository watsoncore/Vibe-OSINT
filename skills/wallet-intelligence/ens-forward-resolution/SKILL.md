---
name: ens-forward-resolution
description: "Запросить и проверить привязку публичного имени .eth к адресу Ethereum через штатный разрешатель Gansar."
version: 0.1.0
category: wallet-intelligence
requires:
  providers: [gansar-agent-api]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Запросить и проверить привязку публичного имени .eth к адресу Ethereum через штатный разрешатель Gansar.

## Когда запускать

Публичное имя .eth указано в документе или в качестве идентификатора исследуемого адреса.

## Входные данные

Одно имя второго или более глубокого уровня в зоне .eth.

## Источники и инструменты

Используйте [документацию Gansar Agent API](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md) и `POST /v2/ens/resolve`. Проверьте ссылку обозревателя, возвращённую для конкретной записи.

## Порядок исследования

Сохраните адрес только при verified. Сравните текущий резолвер и дату наблюдения со ссылками в материалах дела.

## LLM-assisted research

Передайте модели ID источников и сформулируйте проверочный вопрос о результате задачи «Проверка прямой записи ENS». Для утверждения используйте адрес, дату и содержание записи из указанного источника.

## Pivoting

После сверки запустите `wallet-balance-intelligence` в том же деле. Передайте ID основания через `--from-evidence`, если новый запрос опирается на конкретную находку.

## Проверка совпадений

Обратная запись ENS и текущая прямая запись могут расходиться.

## Ошибки и ограничения

Состояние partial сохраняет неполные наблюдения. HTTP 429 означает занятые слоты сбора. Для задачи «Проверка прямой записи ENS» оцените покрытие соответствующего источника перед выводом.

## Формат результата

Результат включает тип наблюдения, ссылку на источник, состояния провайдеров и связанный публичный идентификатор. Пагинация относится к одному снимку.

## Пример запуска

```powershell
vibe-osint run ens-forward-resolution vitalik.eth --case public-chain
vibe-osint report public-chain --format markdown
```

```json
{
  "value": "vitalik.eth"
}
```

Проекция результата в случае неполного покрытия провайдера.

```json
{
  "entity": {
    "type": "ens-name",
    "value": "vitalik.eth"
  },
  "outcomes": [
    {
      "provider": "gansar-agent-api",
      "state": "partial"
    }
  ]
}
```
