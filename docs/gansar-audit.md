# Аудит Gansar

Базовая ревизия исходников Gansar — [51fc1c4](https://github.com/watsoncore/Gansar/tree/51fc1c478db055a53dee253e8bc28b42ef6b9d7f). [Индекс модулей](gansar-module-index.json) перечисляет все отслеживаемые Python-модули `app/`, классы, публичные методы, параметры и строки объявлений. Воспроизвести индекс можно через [scripts/index_gansar.py](../scripts/index_gansar.py) из обоих checkout.

| Область | Вход и выход штатного интерфейса | Источники и доступ из агентов |
|---|---|---|
| Маршрутизация | `detect_candidates(address)`, `canonical_address(chain, value)` | Форматы и контрольные суммы сетей. API проверяет явный список сетей перед сбором |
| Мультичейн-анализ | `analyze_address(address, selected_chains, timeout_seconds, max_txs, deadline, …)` → `AddressReport, graph` | Адаптеры в `app/sources`, управление квотами и сведением в `app/aggregator`. `POST /v2/investigations` |
| Состояние адреса | `AddressReport.balances`, `transactions`, `tokens`, `source_health` | Нативные RPC, индексаторы и публичные обозреватели. Одноразовый сбор и стабильная выдача срезов |
| Финансовая проекция | `project_financial_operations(report)` и сводка анализатора | Нормализация наблюдений, сумма по активу, роль целевого адреса, дедупликация. Агент получает штатные строки транзакций |
| Хронология, контрагенты и пути | `wallet_timeline`, `counterparties`, `activity_chains`, `asset_paths`, `counterparty_ranking` | Статистика по собранной истории. В API доступны хронология, контрагенты и кандидатные пути активности |
| Граф | `build_graph_payload(report)` и `build_nft_graph(report)` | Финансовые и аналитические рёбра, типы узлов, уровни уверенности. Агентский граф отбирает рёбра со ссылками на доказательства |
| Верификация контрактов | `VerifiedContractSource.fetch(address)`, `TronContractEvidenceSource.fetch(address)` | Публичные RPC и обозреватели. Секция contracts передаёт короткие метаданные и ссылку на источник |
| Атрибуция | `app/attribution`, метки, признаки сервисов, отчёт уверенности и сведения о мостах | Публичная контекстная разметка и гипотезы. В агентские секции входят метки и публичные рёбра со ссылками |
| ENS | `EthereumEnsSource.resolve_name(name)` → проверенная прямая запись в `AddressReport` | Ethereum RPC и дополнительные источники метаданных. `POST /v2/ens/resolve` |
| TON NFT | `investigate_ton_nft(query, scope, budget, store_path, …)` → `NFTIntelligenceReport` | TONAPI, TONCenter, публичные обозреватели и on-chain проверки. `POST /v2/ton/nft` обслуживает один NFT-контракт |
| TON-профили и публичные имена | `app/ton_attribution`, `app/sources/web3_identity.py`, Basenames и EAS | Публичные контекстные утверждения, разделённые по источникам. Специализированные desktop-проекции остаются в CLI |
| Режимы обработки | `app/main.py`, `app/search_runtime.py`, `app/search_worker.py`, TON NFT SQLite | Обычный поиск, пакетный запуск, resume, checkpoint и deadline. REST использует ограниченные временные снимки |
| Экспорт | `export_html_report`, `export_nft_dossier`, `export_nft_machine_data`, PDF renderer | Локальные HTML/PDF и файлы рабочего каталога. Vibe-OSINT по API собирает JSON, Markdown и граф дела |

## Сети

| Сеть | Примеры штатных источников анализа |
|---|---|
| Bitcoin | Blockstream, mempool.space |
| Dogecoin | Blockchair, SoChain, OKLink, Dogechain, Dogecoin Core RPC, Bitquery, GetBlock |
| Ethereum | Etherscan, RPC, Blockchair, Ethplorer, Blockscout, ENS |
| BNB Smart Chain | BscScan, RPC, публичные источники токенов |
| Polygon | RPC, PolygonScan, совместимые Etherscan API |
| Arbitrum | RPC, Arbiscan, совместимые Etherscan API |
| Optimism | RPC, Blockscout, Optimistic Etherscan |
| Avalanche | RPC и совместимые Etherscan API |
| Tron | TronScan, TronGrid и проверка метаданных контрактов |
| TON | TONAPI, Tonviewer и штатные источники TON при доступности |
| Solana | Solscan и Solana RPC |

Base фигурирует в публичных источниках атрибуции Gansar. Набор финансовых сетей API берётся из типа `AddressReport.Chain`. Проверенная выдача в live-тестах включает Ethereum и Polygon. Поддержка остальных сетей отражает маршрутизацию исходного анализатора и доступность его источников.
