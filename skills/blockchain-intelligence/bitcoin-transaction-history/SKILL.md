---
name: bitcoin-transaction-history
description: "Разобрать направленность недавних Bitcoin-транзакций и связать адрес с подтверждёнными или неподтверждёнными записями."
version: 0.1.0
category: blockchain-intelligence
requires:
  providers: [gansar]
  tools: [vibe-osint]
  env: []
inputs: [value, limit, offset]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Разобрать направленность недавних Bitcoin-транзакций и связать адрес с подтверждёнными или неподтверждёнными записями.

## Когда запускать

Нужно восстановить ограниченную последовательность входящих и исходящих операций по BTC-адресу и проверить конкретный txid.

## Входные данные

Bitcoin mainnet адрес, предел до 25 записей и смещение от 0 до 99. Этот интерфейс ограничен последними 100 собранными записями.

## Источники и инструменты

[Адаптер Bitcoin Gansar](https://github.com/watsoncore/Gansar/blob/51fc1c478db055a53dee253e8bc28b42ef6b9d7f/app/sources/bitcoin_mempool.py), маршрут `/v1/bitcoin/addresses/{address}/transactions`.

## Порядок исследования

1. Запросите первую страницу, затем указывайте только возвращённое `next_offset`.
2. Проверьте подтверждение каждой операции. Для адреса сравните входы и выходы в satoshi.
3. Сгруппируйте повторные записи по txid с сохранением изменения подтверждения. Сверьте важные транзакции по ссылке обозревателя.

## LLM-assisted research

Попросите модель найти наблюдения с разным статусом подтверждения одной транзакции и предложить вопрос для повторной сверки.

## Pivoting

Откройте страницу txid и проверьте входы, выходы, блок и время. При обновлении истории повторно сверяйте записи, сдвинувшиеся между страницами.

## Проверка совпадений

Часть исходящего перевода может возвращаться сдачей тому же адресу. Используйте чистое изменение суммы, не общую величину всех выходов.

## Ошибки и ограничения

Отсутствие `next_offset` относится к ограниченному окну, а HTTP 429 говорит о занятых слотах API. При изменении mempool относительная пагинация может сдвинуться.

## Формат результата

У каждой записи есть txid, статус, направление, чистая сумма и ребро `appears-in-transaction`. Отчёт отдельно отмечает неполное покрытие.

## Пример запуска

```powershell
vibe-osint run bitcoin-transaction-history 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa --limit 5 --offset 0 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
  "limit": 5,
  "offset": 0
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "gansar",
    "entity": {
      "type": "bitcoin-transaction",
      "value": "0000000000000000000000000000000000000000000000000000000000000000"
    },
    "metadata": {
      "direction": "in",
      "net_sats": 1200,
      "confirmed": true,
      "next_offset": 5
    }
  },
  "example_kind": "contract"
}
```
