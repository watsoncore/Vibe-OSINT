# Источники и границы сборки

## Исходники

| Проект | Что подтверждено |
|---|---|
| [watsoncore/Vibe-OSINT](https://github.com/watsoncore/Vibe-OSINT) | Исходный remote при старте пуст. |
| [eqsit/vibeosint](https://github.com/eqsit/vibeosint/tree/22f178b241db27caf200d6f0b041c8adf16b0bde) | MIT. В `panel/workspace/osint_engine.py` реализованы поиск Serper, чтение страниц и отдельные lookup-функции. `panel/server/mcp_osint.py` связывает MCP с JSON-сессиями и отчётами. `prompt_builder.mjs` собирает промпт из модулей, а `acp_client.mjs` ведёт соединение с агентом. Этот проект использован как референс архитектуры. |
| [Gansar](https://github.com/watsoncore/Gansar/tree/51fc1c478db055a53dee253e8bc28b42ef6b9d7f) | `app.aggregator.analyzer.analyze_address` собирает мультичейн-досье. `app.sources.bitcoin_mempool.BitcoinMempoolSource.fetch` покрывает сводку адреса, транзакции и UTXO Bitcoin mainnet. `app.attribution.normalize.canonical_address` проверяет и нормализует адрес для выбранной сети. Локальный REST-сервис вызывает эти два узких интерфейса. |
| [WhatsMyName](https://github.com/WebBreacher/WhatsMyName) | Основной репозиторий архивирован в ноябре 2026 года. Его датасет имеет смысл только как статический источник для отдельной проверки. |

## Подключённые интерфейсы

| Интерфейс | Вход | Поля ответа | Доступ |
|---|---|---|---|
| GitHub REST | `owner/repo`, страница релизов или имя публичного проекта | `full_name`, `html_url`, `archived`, `tag_name`, `published_at` | Публичный API, токен для повышения квоты по условиям GitHub |
| Brave Web Search | Поисковый запрос, `count` | `web.results[]` с адресом страницы и сниппетом | API-ключ, условия поиска и хранения зависят от плана |
| Brave LLM Context | Запрос, лимит URL и токенов | `grounding.generic[]` с адресом страницы и фрагментами | API-ключ и доступ к LLM Context |
| TGStat Posts Search | Запрос, `limit`, `offset`, `hideDeleted` | `response.items[]` с `link`, `text`, `date` | Токен и тариф для поиска публикаций |
| IANA RDAP | DNS-имя | Bootstrap `services`, затем регистрационные `status` и `events` | Публичный, лимит задаёт реестр |
| RIPEstat Network Info | Один глобальный unicast IP | `data.prefix`, `data.asns` | Публичный, квота RIPEstat |
| GLEIF | LEI с корректной контрольной суммой | `entity.legalName`, юрисдикция, статусы сущности и регистрации | Публичный API |
| HIBP Latest Breach | Запрос без параметров | `Name`, `AddedDate`, `BreachDate`, `DataClasses` | Публичный каталог |
| HIBP Subscribed Domains | API-ключ подписки, домен для отбора результата | `DomainName`, `PwnCount` | Подписка и предварительно подтверждённый домен. В журнале только позиция выбранного домена и агрегат |
| Gansar REST | Валидный Bitcoin mainnet адрес, `limit` и `offset` для транзакций | Сводка в satoshi, время и направление операций, URL обозревателя | Локальный сервис, публичный Bitcoin-источник |

## Проверки и покрытие

Расширение 0.2.0 использует [мультичейн-реестр Gansar, Blockscout и Esplora](../catalogs/providers.yaml). Классы источников, точные маршруты и отделение аналитики от исходных наблюдений описаны в [аудите Gansar](gansar-audit.md).

Реестр описывает реализованные адаптеры. Для коммерческих API с обязательными ключами тесты используют контрактные ответы, доступность на конкретном тарифе проверяется отдельно. У бесплатных источников даты в реестре отражают проверку интерфейса и зафиксированы после smoke-тестов. Список актуальных возможностей CLI выводит `vibe-osint skills`.

Сбор паролей, поиск по украденным аккаунтам и автоматические сценарии активного сетевого тестирования отсутствуют. Для подключения дополнительных корпоративных и защитных источников нужно подтвердить доступный API и права на обработку результатов. Активность и квоты остальных источников из исходного ТЗ требуют отдельной проверки.
