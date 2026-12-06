---
name: legal-entity-identifier
description: "Сверить юридическое имя, юрисдикцию и актуальный статус регистрации по точному Global Legal Entity Identifier."
version: 0.1.0
category: corporate-intelligence
requires:
  providers: [gleif]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Сверить юридическое имя, юрисдикцию и актуальный статус регистрации по точному Global Legal Entity Identifier.

## Когда запускать

В публичном документе есть LEI и требуется проверить, какое юридическое лицо он обозначает.

## Входные данные

Двадцатисимвольный LEI. Локально проверяется MOD 97, затем используется нормализованный регистр.

## Источники и инструменты

[GLEIF API](https://www.gleif.org/en/lei-data/gleif-api), запись `GET /api/v1/lei-records/{lei}`.

## Порядок исследования

1. Проверьте контрольные цифры и запросите запись.
2. Сверьте `attributes.lei` с искомым номером.
3. Извлеките `entity.legalName.name`, юрисдикцию и два статуса. Отдельно свяжите LEI и буквальное наименование.

## LLM-assisted research

Запросите вопрос для проверки расхождений в юридическом имени между реестрами и укажите ID записи GLEIF.

## Pivoting

Используйте юрисдикцию и точное имя при сверке с корпоративным реестром, если нужна история переименований.

## Проверка совпадений

Торговый бренд и юридическое имя дочерней компании могут совпадать лишь частично. Проверяйте LEI, юрисдикцию и дату реестровой записи.

## Ошибки и ограничения

HTTP 404 означает, что точный LEI не найден. `LAPSED` относится к статусу регистрации LEI, а статус самого юрлица смотрите отдельно.

## Формат результата

Отчёт содержит URL реестра, обе категории статуса и связь `registered-legal-name`.

## Пример запуска

```powershell
vibe-osint run legal-entity-identifier H7FNTJ4851HG0EXQ1Z70 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "H7FNTJ4851HG0EXQ1Z70"
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "gleif",
    "entity": {
      "type": "lei",
      "value": "H7FNTJ4851HG0EXQ1Z70"
    },
    "metadata": {
      "jurisdiction": "GB"
    }
  },
  "relationships": [
    {
      "predicate": "registered-legal-name"
    }
  ]
}
```
