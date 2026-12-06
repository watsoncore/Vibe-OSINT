---
name: telegram-mention-research
description: "Найти доступные по публичным ссылкам публикации Telegram о проекте и сохранить дату, выдержку и канал."
version: 0.1.0
category: telegram-intelligence
requires:
  providers: [tgstat]
  tools: [vibe-osint]
  env: [TGSTAT_API_TOKEN]
inputs: [value, limit, offset]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Найти доступные по публичным ссылкам публикации Telegram о проекте и сохранить дату, выдержку и канал.

## Когда запускать

Нужно проверить, когда и в каких публичных каналах Telegram упоминался проект либо его публичный релиз.

## Входные данные

Передайте название проекта, размер страницы и `offset` до 500. Доступ задаётся токеном Posts Search.

## Источники и инструменты

[TGStat Posts Search](https://api.tgstat.ru/docs/ru/posts/search.html) и [объект Post](https://api.tgstat.ru/docs/ru/objects/Post.html).

## Порядок исследования

1. Передайте точное название через `q` и включите `hideDeleted`.
2. Проверьте публичный формат `t.me/{channel}/{post}` и преобразуйте дату публикации в UTC.
3. Откройте публикацию и проверьте, предшествует ли ей исходное сообщение или пересылка.

## LLM-assisted research

Попросите модель предложить вопрос о цитате или времени. Историю пересылок проверяйте в исходной публикации вручную.

## Pivoting

При необходимости возьмите следующую страницу через `offset`. Для упоминаний вне Telegram используйте `project-web-mentions`.

## Проверка совпадений

Публикации с тем же текстом могут быть копиями одной новости. Сопоставьте времена и внешние ссылки, прежде чем считать каналы независимыми.

## Ошибки и ограничения

При HTTP 200 и `status` провайдера со значением, отличным от `ok`, выводится `provider-rejected`. Поиск не включает ссылки из закрытых пространств.

## Формат результата

Запишите дату, краткий фрагмент, URL публикации, ID канала и сообщения. Сообщите, когда проверялась доступность ссылки.

## Пример запуска

```powershell
vibe-osint run telegram-mention-research OpenStreetMap --limit 5 --offset 0 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "OpenStreetMap",
  "limit": 5,
  "offset": 0
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "tgstat",
    "verification_status": "indexed_excerpt",
    "metadata": {
      "channel_id": 12345,
      "post_id": 67890
    }
  }
}
```
