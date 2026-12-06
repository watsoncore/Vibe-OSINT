---
name: blockchain-wallet-research
description: "Получить публичную сводку адреса Bitcoin mainnet через штатный адаптер Gansar."
version: 0.1.0
category: blockchain-intelligence
requires:
  providers: [gansar]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Получить публичную сводку адреса Bitcoin mainnet через штатный адаптер Gansar.

## Когда запускать

Есть точный публичный BTC-адрес. Требуется воспроизводимый снимок средств и числа известных транзакций.

## Входные данные

Публичный адрес mainnet в поддерживаемом Bitcoin формате, без URI платежа и приватных данных.

## Источники и инструменты

[BitcoinMempoolSource в Gansar](https://github.com/watsoncore/Gansar/blob/51fc1c478db055a53dee253e8bc28b42ef6b9d7f/app/sources/bitcoin_mempool.py), сервис `/v1/bitcoin/addresses/{address}`.

## Порядок исследования

1. Проверьте адрес через `canonical_address` в Gansar.
2. Получите сводку адреса у обозревателя через `BitcoinMempoolSource`.
3. Сохраните баланс в satoshi, общий счётчик операций и признак частичного покрытия. Сверьте независимый обозреватель для значимых выводов.

## LLM-assisted research

Предложите вопрос о том, включает ли текущий баланс неподтверждённые операции. Ссылайтесь на наблюдение и его ограничения.

## Pivoting

Запустите `bitcoin-transaction-history` в том же деле, чтобы открыть ссылки на операции, покрытые ответом Gansar.

## Проверка совпадений

Адрес из другого блокчейна либо testnet не приравнивается к Bitcoin mainnet. Баланс адреса не устанавливает личность владельца.

## Ошибки и ограничения

HTTP 503 указывает на недоступный Gansar. HTTP 504 означает, что сбор не успел завершиться. Отсутствие сводки не преобразуется в нулевой баланс.

## Формат результата

Одна запись для BTC-адреса с веб-ссылкой обозревателя, суммой в satoshi, счётчиком и ограничениями покрытия.

## Пример запуска

```powershell
vibe-osint run blockchain-wallet-research 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "gansar",
    "entity": {
      "type": "bitcoin-address",
      "value": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa"
    },
    "metadata": {
      "balance_sats": 100000,
      "transaction_count": 20,
      "partial": true
    }
  },
  "example_kind": "contract"
}
```
