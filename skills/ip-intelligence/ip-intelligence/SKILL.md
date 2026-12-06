---
name: ip-intelligence
description: "Определить наблюдаемый BGP-префикс и его origin ASNs по RIPE RIS для единственного публичного IP."
version: 0.1.0
category: ip-intelligence
requires:
  providers: [ripestat]
  tools: [vibe-osint]
  env: []
inputs: [value]
outputs: [findings, relationships, outcomes]
implementation: executable
---

## Назначение

Определить наблюдаемый BGP-префикс и его origin ASNs по RIPE RIS для единственного публичного IP.

## Когда запускать

Нужен контекст маршрутизации для одного публичного IP, например при документировании сетевой принадлежности сервиса.

## Входные данные

Один глобальный unicast IPv4 или IPv6. Префиксы, multicast, локальные и private адреса входной схемой отклоняются.

## Источники и инструменты

[RIPEstat Network Info](https://stat.ripe.net/docs/data-api/api-endpoints/network-info), запрос `data/network-info/data.json?resource={ip}`.

## Порядок исследования

1. Нормализуйте адрес и запросите Network Info.
2. Проверьте, что адрес находится внутри `data.prefix`.
3. Сохраните все доступные origin ASN в пределах ответа. Проведите связи от адреса к префиксу и от префикса к ASN.

## LLM-assisted research

Попросите модель обозначить расхождение, если в разное время появились разные origin ASN. Дайте ей оба ID наблюдений.

## Pivoting

Для сети с несколькими origin ASN проверьте временное окно и рост числа наблюдений через исторические данные RIPE RIS.

## Проверка совпадений

Префикс может обслуживать anycast. ASN маршрута описывает объявление маршрута, а географическое положение требует другого подтверждения.

## Ошибки и ограничения

Пустой `prefix` означает отсутствие наблюдения в данном ответе RIS. Таймаут и HTTP 429 передаются раздельно.

## Формат результата

Одна находка о покрывающем префиксе и рёбра `covered-by` / `announced-by` с её ID.

## Пример запуска

```powershell
vibe-osint run ip-intelligence 1.1.1.1 --case example
vibe-osint report example --format markdown
```

```json
{
  "value": "1.1.1.1"
}
```

Сокращённый иллюстративный результат.

```json
{
  "finding": {
    "source": "ripestat",
    "metadata": {
      "prefix": "1.1.1.0/24",
      "origin_asns": [
        13335
      ]
    }
  },
  "relationships": [
    {
      "predicate": "covered-by"
    },
    {
      "predicate": "announced-by"
    }
  ]
}
```
