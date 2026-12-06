---
name: github-release-history
description: "Восстановить порядок опубликованных GitHub Releases с датами публикации и отметками prerelease."
version: 0.1.0
category: github-intelligence
requires:
  providers: [github]
  tools: [vibe-osint]
  env: []
inputs: [value, limit, page]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Восстановить порядок опубликованных GitHub Releases с датами публикации и отметками prerelease.

## Когда запускать

Нужно выяснить, когда конкретная версия стала доступна в GitHub Releases и как она соотносится с другими версиями.

## Входные данные

Передайте `owner/repo`, `page` от 1 до 20 и до 20 записей на страницу.

## Источники и инструменты

После проверки публичности репозитория вызовите [GitHub List releases](https://docs.github.com/en/rest/releases/releases#list-releases), путь `GET /repos/{owner}/{repo}/releases`.

## Порядок исследования

1. Запросите карточку репозитория с проверкой публичности.
2. Получите выбранную страницу `releases` с `per_page`.
3. Отберите опубликованные записи, сравните `published_at`, `tag_name` и `prerelease`, затем свяжите каждую версию с репозиторием.

## LLM-assisted research

Используйте `check-date` для вопроса о порядке релизов. Для ответа сверяйте метку предварительной версии и дату на странице релиза.

## Pivoting

Увеличьте `page`, когда первая страница не охватывает нужный период. Для релиза вне GitHub приложите официальный журнал выпуска отдельно.

## Проверка совпадений

Теги `v3.14.0rc1` и `v3.14.0` относятся к разным публикациям. URL релиза и полный тег дают однозначную ссылку.

## Ошибки и ограничения

HTTP 403 может означать исчерпанную квоту. Пустая страница оставляет статус `empty`, а релиз, опубликованный только на сайте проекта, требует отдельного источника.

## Формат результата

Каждая запись даёт дату публикации, ссылку и связь `published-release`. В отчёте последовательно перечислите предварительные и стабильные версии.

## Пример запуска

```powershell
vibe-osint run github-release-history psf/requests --limit 3 --page 1 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "psf/requests",
  "limit": 3,
  "page": 1
}
```

Сокращённый иллюстративный результат.

```json
{
  "relationships": [
    {
      "predicate": "published-release",
      "subject": {
        "type": "github-repository",
        "value": "psf/requests"
      },
      "object": {
        "type": "github-release",
        "value": "psf/requests@v2.34.2"
      }
    }
  ]
}
```
