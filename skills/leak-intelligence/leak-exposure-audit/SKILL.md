---
name: leak-exposure-audit
description: "Проверить агрегированный снимок экспозиции только по домену, который подтверждён в подписке HIBP."
version: 0.1.0
category: leak-intelligence
requires:
  providers: [hibp-subscription]
  tools: [vibe-osint]
  env: [VIBE_HIBP_API_KEY]
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Проверить агрегированный снимок экспозиции только по домену, который подтверждён в подписке HIBP.

## Когда запускать

Оператор контролирует домен, уже подтвердил его в HIBP и хочет проверить последнее агрегированное состояние подписки.

## Входные данные

Точное DNS-имя подтверждённого домена и ключ подписки в `VIBE_HIBP_API_KEY`.

## Источники и инструменты

[HIBP Subscribed Domains](https://haveibeenpwned.com/API/v3#SubscribedDomains), `GET /subscribedDomains`.

## Порядок исследования

1. Получите список подтверждённых в подписке доменов через авторизованный API.
2. Оставьте точное совпадение `DomainName` и поле `PwnCount`.
3. Зафиксируйте состояние агрегата в локальном деле. Значение `null` сохраните как отсутствующий результат предыдущего поиска.

## LLM-assisted research

Агрегат подписки остаётся в локальном журнале. Вывод инструкции по проверке даты снимка не требует передачи этой записи модели.

## Pivoting

Сравните агрегат с предыдущим запуском и датой обновления публичного каталога HIBP. При отсутствии домена проверьте верификацию в своей панели подписки.

## Проверка совпадений

Подписка на `example.com` и запись для `other.example.com` считаются разными строками. Одного похожего имени недостаточно.

## Ошибки и ограничения

`domain-not-subscribed` означает отсутствие точной строки. HTTP 401 и 403 указывают на ключ или ограничения подписки.

## Формат результата

Сводка показывает только `affected_count` для указанного домена и объясняет, что значение относится к последнему поиску.

## Пример запуска

```powershell
vibe-osint run leak-exposure-audit example.com --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "example.com"
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "hibp-subscription",
    "entity": {
      "type": "domain",
      "value": "example.com"
    },
    "metadata": {
      "affected_count": 7
    }
  },
  "example_kind": "contract"
}
```
