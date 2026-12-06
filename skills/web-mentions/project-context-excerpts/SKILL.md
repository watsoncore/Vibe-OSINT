---
name: project-context-excerpts
description: "Получить извлечённые контекстные фрагменты веб-страниц и привязать их к источникам для ручной проверки."
version: 0.1.0
category: web-mentions
requires:
  providers: [brave-context]
  tools: [vibe-osint]
  env: [BRAVE_API_KEY]
inputs: [value, limit]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Получить извлечённые контекстные фрагменты веб-страниц и привязать их к источникам для ручной проверки.

## Когда запускать

Короткий сниппет не даёт понять, что утверждает страница о публичном проекте, или два результата расходятся в важных деталях.

## Входные данные

Введите точное название проекта и число URL. Размер контекста ограничен 2048 токенами на запрос.

## Источники и инструменты

[Brave LLM Context](https://api-dashboard.search.brave.com/documentation/services/llm-context), `GET /res/v1/llm/context`, выдача `grounding.generic[].snippets`.

## Порядок исследования

1. Запросите извлечённые фрагменты для точной фразы.
2. Сопоставьте первые два пригодных фрагмента с URL из каждого объекта `generic`.
3. Откройте исходную страницу и проверьте, где находится фраза и к чему она относится.

## LLM-assisted research

Используйте модель, чтобы сформулировать вопрос о контексте цитаты. Укажите оба ID, если меняется смысл утверждения между страницами.

## Pivoting

Если цитируется первичная публикация, найдите её по названию и сверяйте с сохранённой выдержкой.

## Проверка совпадений

Название проекта в боковом меню или подписи ссылки не обязательно относится к основному тексту. Проверяйте заголовок раздела и соседние предложения.

## Ошибки и ограничения

HTTP 401 указывает на проблему ключа, HTTP 403 может указывать на отсутствие доступа к LLM Context по тарифу.

## Формат результата

Сохраните до двух коротких фрагментов на URL, найденный заголовок и статус `indexed_excerpt`.

## Пример запуска

```powershell
vibe-osint run project-context-excerpts OpenStreetMap --limit 3 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "OpenStreetMap",
  "limit": 3
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "brave-context",
    "verification_status": "indexed_excerpt",
    "source_url": "https://www.openstreetmap.org/about"
  }
}
```
