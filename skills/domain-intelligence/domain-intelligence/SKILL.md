---
name: domain-intelligence
description: "Проверить даты и статусы регистрации домена через RDAP-сервер, делегированный IANA."
version: 0.1.0
category: domain-intelligence
requires:
  providers: [iana-rdap]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Проверить даты и статусы регистрации домена через RDAP-сервер, делегированный IANA.

## Когда запускать

Нужно установить, что реестр сообщает о регистрации домена, либо проверить дату изменения записи.

## Входные данные

Передайте DNS-имя в Unicode или ASCII. Ввод не включает схему, порт, путь или query.

## Источники и инструменты

[Реестр RDAP IANA](https://www.iana.org/assignments/rdap-dns/) и [формат RDAP](https://www.rfc-editor.org/rfc/rfc9083).

## Порядок исследования

1. Преобразуйте имя в IDNA и выделите TLD.
2. Получите первый HTTPS endpoint из записи IANA и вызовите `/domain/{name}`.
3. Сверьте `objectClassName`, `ldhName`, `status` и события регистрации, изменения и истечения.

## LLM-assisted research

Предложите проверить, к какому типу события относится дата. При неоднозначном названии используйте словарь событий из RFC.

## Pivoting

При расхождении дат найдите предыдущее наблюдение в том же деле и проверьте описание полей у конкретного реестра.

## Проверка совпадений

Дата последнего изменения записи и дата первичной регистрации различаются. Для сопоставления IDN проверяйте ASCII-имя.

## Ошибки и ограничения

Отсутствие TLD в HTTPS bootstrap даёт `unavailable-tld`. HTTP 404 относится к запрошенному имени у конкретного реестра.

## Формат результата

Отчёт показывает URL RDAP, статусы и структурированные даты событий. Поля контактов не включаются.

## Пример запуска

```powershell
vibe-osint run domain-intelligence example.com --case example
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
    "entity": {
      "type": "domain",
      "value": "example.com"
    },
    "source": "iana-rdap",
    "metadata": {
      "events": {
        "registration": "1995-08-14T04:00:00Z"
      }
    }
  }
}
```
