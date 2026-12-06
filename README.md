# Vibe-OSINT

Vibe-OSINT собирает проверяемые сведения о публичных проектах, организациях, доменах и блокчейн-адресах. CLI сохраняет каждый запуск в SQLite, включая статус каждого источника. Из одного дела можно выгрузить JSON, граф или читаемый Markdown-отчёт.

Каталог содержит 28 навыков, в том числе 14 на базе Gansar. Он покрывает веб-упоминания, публичные публикации Telegram, GitHub, регистрационные и маршрутизационные сведения, корпоративные реестры, аудит подписки HIBP и исследования в 11 блокчейн-сетях. У каждого навыка есть методика, входная схема и условия проверки.

## Установка

Нужен Python 3.11 или новее. Для CLI достаточно `pip install .`. В Windows установите окружение для разработки и обоих MCP-серверов через `uv`.

```powershell
uv sync --python 3.12 --extra mcp --extra api
uv run skill-lint
uv run vibe-osint skills
uv run vibe-osint providers
```

Для Brave и TGStat задайте `BRAVE_API_KEY` и `TGSTAT_API_TOKEN` в среде процесса. GitHub работает с публичными данными без ключа, квота с `VIBE_GITHUB_TOKEN` зависит от авторизации. `VIBE_HIBP_API_KEY` нужен для просмотра сводки подписки по верифицированному домену. См. [.env.example](.env.example).

## Первое дело

Возьмём публичный репозиторий Requests. Сначала получим карточку GitHub, затем выпущенные релизы и список источников в отчёте.

```powershell
uv run vibe-osint run github-repository-record psf/requests --case requests
uv run vibe-osint run github-release-history psf/requests --case requests --limit 3
uv run vibe-osint report requests --format markdown --output requests.md
uv run vibe-osint report requests --format graph
```

Карточка GitHub возвращает наблюдение с `entity.type = github-repository`, URL репозитория и метаданными, включая статус архивации. Релизы добавляют связи `published-release` со ссылками на конкретные записи. У поиска в индексе статус `indexed_excerpt`. Для проверки контекста откройте исходную публикацию. [Отчёт, полученный живым запросом](examples/requests.md).

```powershell
uv run vibe-osint run project-web-mentions "OpenStreetMap" --case osm --limit 5
uv run vibe-osint run project-context-excerpts "OpenStreetMap" --case osm --limit 3
uv run vibe-osint run username-mention-research python --case python-org --limit 3
uv run vibe-osint run domain-intelligence example.com --case registry
uv run vibe-osint run ip-intelligence 1.1.1.1 --case registry
```

Если источник вернул ошибку, она попадёт в `outcomes` отдельно от наблюдений. При сбое всех источников CLI запишет запуск и вернёт код 2. SQLite хранится в `.vibe-osint/`, путь задаёт `VIBE_DATA_DIR`. Для раздельных рабочих контекстов задавайте разные каталоги данных.

Когда публикация даёт новое направление поиска, передайте её ID через `run --from-evidence ev-… --case requests`. CLI проверяет принадлежность находки к делу и сохраняет ссылку на неё. `vibe-osint compare requests ev-… ev-…` показывает, относятся ли две находки к одному источнику или одному нормализованному идентификатору.

## Gansar и агенты

Gansar API вызывает штатный мультичейн-анализатор и сохраняет ограниченный снимок адреса. Vibe-OSINT преобразует транзакции, балансы, токены, хронологию, метки, контрагентов, контракты, пути и граф из этого снимка в наблюдения со ссылками. Также доступны проверка прямой записи ENS, наблюдения по TON NFT и прямые запросы к Blockscout и Esplora.

```powershell
uv run vibe-osint run multi-chain-address-research 0x0000000000000000000000000000000000000000 --chains eth polygon --case chain
uv run vibe-osint investigate-chain 0x0000000000000000000000000000000000000000 --chain eth --case chain --max-steps 3
uv run vibe-osint report chain --format graph
uv run vibe-osint catalog tools
uv run vibe-osint export-skills ./portable-skills
```

Инструкции для [Gansar](integrations/gansar/README.md), [Hermes](integrations/hermes/README.md), [Open WebUI](integrations/open-webui/README.md), [Codex](integrations/codex/README.md), [Claude Code](integrations/claude-code/README.md), [Python-фреймворков](integrations/agent-frameworks/README.md) и [Ollama и LM Studio](integrations/local-models/README.md).

Команда `investigate-chain --llm` позволяет настроенной локальной модели выбрать следующую доступную секцию снимка или проверку Ethereum через Blockscout. Исследование ограничено пятью шагами и 90 секундами. Журнал сохраняет выбор, результаты и связь с предыдущим наблюдением. `llm-check` проверяет вызов инструмента, а `suggest` выводит вопросы для ручной проверки.

Каталоги включают [навыки](catalogs/skills.yaml), [провайдеров](catalogs/providers.yaml), [инструменты](catalogs/tools.yaml), [серверы MCP](catalogs/mcp-servers.yaml) и [фреймворки](catalogs/frameworks.yaml). См. [аудит Gansar](docs/gansar-audit.md), [исследование внешних решений](docs/ecosystem-audit.md), [пример живого дела](examples/blockchain-case.json) и [результаты проверки](docs/integration-status.md).
