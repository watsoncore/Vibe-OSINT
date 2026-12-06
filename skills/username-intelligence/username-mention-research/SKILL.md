---
name: username-mention-research
description: Проверить публичный GitHub-аккаунт организации и собрать кандидаты по её имени в веб-поиске и публичных публикациях Telegram.
version: 0.1.0
category: username-intelligence
requires:
  providers: [github, brave-search, tgstat]
  tools: [vibe-osint]
  env: [BRAVE_API_KEY, TGSTAT_API_TOKEN]
inputs: [value, limit, offset]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Проверить публичное имя организации на GitHub, затем собрать открытые упоминания этой строки для ручной сверки.

## Когда запускать

Публичный GitHub-аккаунт указан на сайте проекта, в документации или другом источнике. Нужно проверить публичные упоминания организации.

## Входные данные

Передайте один GitHub handle организации без символа `@`, лимит выдачи и смещение для TGStat.

## Источники и инструменты

[Публичная карточка GitHub Organization](https://docs.github.com/en/rest/orgs/orgs#get-an-organization), [Brave Web Search](https://api-dashboard.search.brave.com/documentation/services/web-search) и [TGStat Posts Search](https://api.tgstat.ru/docs/ru/posts/search.html).

## Порядок исследования

1. Запросите `GET /orgs/{handle}` без GitHub-токена. Сверьте ответ `type = Organization` и значение `login`.
2. При успешной сверке отправьте точный handle в Brave и TGStat. Сохраните краткие фрагменты с URL первоисточника.
3. Проверьте релевантные страницы по официальным ссылкам, названию проекта и хронологии упоминаний.

## LLM-assisted research

Передайте модели ID карточки и найденных фрагментов. Сформулируйте вопрос, какие конкретные упоминания требуют проверки на сайте организации.

## Pivoting

Используйте фактическое название из `name` в отдельном `project-web-mentions`. Чтобы сохранить связь, передайте ID карточки через `--from-evidence`.

## Проверка совпадений

Слово `python` встречается в текстах про язык, организацию и животных. Сверяйте ссылки на официальный сайт и точное имя, прежде чем отнести публикацию к организации.

## Ошибки и ограничения

Если GitHub вернул 404 или не подтвердил организацию, веб-поиск и TGStat получают статус `skipped`. При отсутствии ключей карточка GitHub остаётся доступной.

## Формат результата

Публичная карточка содержит имя организации, handle и ссылку на GitHub. Индексированные кандидаты отображаются отдельными наблюдениями со статусом `indexed_excerpt`.

## Пример запуска

```powershell
vibe-osint run username-mention-research python --case python-org --limit 3
vibe-osint report python-org --format markdown
```

```json
{"value":"python","limit":3,"offset":0}
```

Проекция записи GitHub и статусов при запуске без ключей поиска.

```json
{
  "finding": {"source":"github","source_url":"https://github.com/python","entity":{"type":"github-organization","value":"python"}},
  "outcomes": [{"provider":"github","state":"ok"},{"provider":"brave-search","state":"error","code":"missing-api-key"},{"provider":"tgstat","state":"error","code":"missing-api-key"}]
}
```
