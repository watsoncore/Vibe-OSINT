---
name: project-web-mentions
description: "Сопоставить результаты точного веб-поиска по названию проекта с отдельным поиском публичных репозиториев."
version: 0.1.0
category: web-mentions
requires:
  providers: [brave-search, github]
  tools: [vibe-osint]
  env: [BRAVE_API_KEY]
inputs: [value, limit]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Сопоставить результаты точного веб-поиска по названию проекта с отдельным поиском публичных репозиториев.

## Когда запускать

Вы изучаете публичный проект или продукт, знаете его публичное название и хотите найти страницы с материалами для последующей сверки.

## Входные данные

Введите название проекта без поисковых операторов. `limit` задаёт максимум результатов от каждого источника.

## Источники и инструменты

[Brave Web Search](https://api-dashboard.search.brave.com/documentation/services/web-search) с точной фразой и [GitHub Search repositories](https://docs.github.com/en/rest/search/search#search-repositories) с `in:name,description is:public`.

## Порядок исследования

1. Отправьте точную фразу в Brave и независимо передайте её в поиск GitHub.
2. Откройте наиболее близкие результаты и сверьте название, владельца пространства имён и официальный домен.
3. Для материала с тем же URL укажите общее происхождение даже при находках из нескольких индексов.

## LLM-assisted research

Передайте модели сохранённые выдержки. Запросите вопрос о расхождении названий и сверяйте найденные признаки по указанному ID.

## Pivoting

Передайте публичное имя проекта в `project-context-excerpts` для длинных фрагментов. Для найденного `owner/repo` отдельно получите карточку GitHub.

## Проверка совпадений

Популярный репозиторий, который просто упоминает OpenStreetMap в описании, может быть сторонней интеграцией. Проверьте ссылку из официальной документации.

## Ошибки и ограничения

Без BRAVE_API_KEY GitHub остаётся доступен. `incomplete_results=true` в GitHub означает частичную выдачу.

## Формат результата

Отчёт перечисляет кандидатов с URL и состояниями индексов. Подтверждённое совпадение требует сверки первоисточника.

## Пример запуска

```powershell
vibe-osint run project-web-mentions OpenStreetMap --limit 5 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "OpenStreetMap",
  "limit": 5
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "brave-search",
    "verification_status": "indexed_excerpt"
  },
  "outcomes": [
    {
      "provider": "brave-search",
      "state": "ok"
    },
    {
      "provider": "github",
      "state": "ok"
    }
  ]
}
```
