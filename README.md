# Vibe-OSINT

Vibe-OSINT собирает проверяемые сведения о публичных проектах, организациях, доменах и блокчейн-адресах. CLI сохраняет каждый запуск в SQLite, включая статус каждого источника. Из одного дела можно выгрузить JSON, граф или читаемый Markdown-отчёт.

Стартовый каталог содержит 13 навыков. Он покрывает веб-упоминания, публичные публикации Telegram, GitHub, регистрационные и маршрутизационные сведения, корпоративные реестры, проверку подписки HIBP и Bitcoin. У каждого навыка есть методика, входная схема и известные ограничения.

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

Gansar API запускается отдельным процессом и использует Bitcoin-адаптер Gansar. В API доступны сводка адреса и ограниченная пагинация транзакций. MCP-клиент обращается к этому API, а Vibe-OSINT преобразует ответ в наблюдения со ссылками на блокчейн-обозреватель.

Инструкции для [Gansar](integrations/gansar/README.md), [Hermes](integrations/hermes/README.md), [Open WebUI](integrations/open-webui/README.md), [Codex](integrations/codex/README.md), [Claude Code](integrations/claude-code/README.md) и [Ollama и LM Studio](integrations/local-models/README.md).

Локальная модель может предложить вопросы для проверки после сбора материалов. Каждый вопрос ссылается на ID уже записанных наблюдений. Команда `llm-check` проверяет реальный вызов функции на выбранной модели. Команда `suggest` выводит вопросы для проверки человеком.

За сведениями об интерфейсах, квотах и статусе проверки обращайтесь к [реестру провайдеров](providers/registry.yaml) и [заметкам по источникам](docs/sources.md). Список навыков и входных схем лежит в [каталоге](skills/catalog.yaml).
