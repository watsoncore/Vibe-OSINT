---
name: github-repository-record
description: "Получить публичные метаданные GitHub и проверить, какой репозиторий обозначает owner/repo."
version: 0.1.0
category: github-intelligence
requires:
  providers: [github]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Получить публичные метаданные GitHub и проверить, какой репозиторий обозначает owner/repo.

## Когда запускать

Есть точная ссылка на репозиторий, а в отчёте нужно зафиксировать владельца пространства имён, состояние архива и ветку по умолчанию.

## Входные данные

Передайте `owner/repo` без URL и суффикса `.git`. Сохраните исходное написание для проверки переноса.

## Источники и инструменты

Используйте [GitHub REST Get a repository](https://docs.github.com/en/rest/repos/repos#get-a-repository), путь `GET /repos/{owner}/{repo}` и CLI `vibe-osint`.

## Порядок исследования

1. Проверьте синтаксис пары `owner/repo`.
2. Сравните `full_name` и `html_url` из API с исходной ссылкой.
3. Зафиксируйте `archived`, `fork`, `default_branch`, SPDX и время последнего push отдельно от истории релизов.

## LLM-assisted research

Попросите модель составить вопрос о переносе репозитория или расхождении названий. Дайте ей ID карточки и сравните вопрос с данными API.

## Pivoting

Для опубликованных версий запустите `github-release-history` в том же деле. При переносе возьмите новое имя из официальной ссылки и запустите повторно.

## Проверка совпадений

Репозитории `python/cpython` и `foo/cpython` имеют одинаковую короткую часть. Сопоставляйте обе части имени и признак форка.

## Ошибки и ограничения

HTTP 404 означает, что карточка недоступна с текущими правами. Публичность подтверждает поле `private=false`. Лимиты GitHub смотрите в `outcomes`.

## Формат результата

Одна запись `github-repository` с URL канонической карточки и полями состояния. Итоговый отчёт отмечает последнее обновление отдельно от даты релиза.

## Пример запуска

```powershell
vibe-osint run github-repository-record python/cpython --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "python/cpython"
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "github",
    "entity": {
      "type": "github-repository",
      "value": "python/cpython"
    },
    "source_url": "https://github.com/python/cpython",
    "metadata": {
      "archived": false,
      "default_branch": "main"
    }
  }
}
```
