# Vibe-OSINT

Vibe-OSINT помогает разобраться в публичных данных и потом вспомнить, откуда взялся каждый вывод. GitHub, реестры, DNS, блокчейны, документы и снимки спутников живут в разных местах. Собрать всё по вкладкам легко. Объяснить через неделю, какая из них доказывала вывод, уже веселее.

В [каталоге](catalogs/skills.yaml) 506 навыков. У каждого свой вопрос, источники, порядок проверки и пример.

| Вид навыка | Сколько | Как работает |
|---|---:|---|
| Исполняемый | 34 | Запускается через `vibe-osint run`. CLI сохраняет наблюдения и исходы провайдеров в SQLite. |
| Инструментальный | 269 | Агент или исследователь выполняет шаги в конкретном MCP, CLI, обозревателе или внешнем API. |
| Методологический | 203 | Исследователь или агент сверяет источники, проверяет гипотезу или собирает отчёт. |

У CLI 19 зарегистрированных провайдеров. Среди новых источников Crossref, DataCite, USGS, Federal Register, World Bank и Google Public DNS. Для этих шести ключи не нужны.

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

Если источник упал, ищите причину в `outcomes`. Когда упали все, CLI запишет запуск и вернёт код 2. В отчёте будет видно, где запрос не сработал и где источник ответил пустым результатом. SQLite живёт в `.vibe-osint/`. Задайте `VIBE_DATA_DIR`, если хотите хранить дела отдельно.

Когда публикация даёт новое направление поиска, передайте её ID через `run --from-evidence ev-… --case requests`. CLI проверяет принадлежность находки к делу и сохраняет ссылку на неё. `vibe-osint compare requests ev-… ev-…` показывает, относятся ли две находки к одному источнику или одному нормализованному идентификатору.

## Gansar

Gansar собирает снимки публичных адресов в 11 сетях. Снимок можно прочитать по секциям, продолжить после перезапуска API и выгрузить в HTML или PDF. Пакет принимает до восьми адресов и возвращает статус каждого по отдельности. MCP сохраняет экспорт локально и возвращает путь и SHA-256. [Запуск API и список операций](integrations/gansar/README.md).

```powershell
uv run vibe-osint run multi-chain-address-research 0x0000000000000000000000000000000000000000 --chains eth polygon --case chain
uv run vibe-osint investigate-chain 0x0000000000000000000000000000000000000000 --chain eth --case chain --max-steps 3 --llm
uv run vibe-osint report chain --format graph
```

С `--llm` модель выбирает следующую доступную секцию или проверку в Blockscout, а CLI выполняет запрос и сохраняет выбор вместе с наблюдениями. Сверка Ethereum-баланса использует целые wei. Если источники смотрели на разные высоты блоков, это остаётся ограничением проверки. `vibe-osint llm-check` проверяет tool calling, а `vibe-osint suggest chain` предлагает вопросы с ID уже собранных наблюдений. [Настройка локальных моделей](integrations/local-models/README.md).

## Установка навыков в агент

Запускайте из каталога проекта или передайте `--workspace` явно. Без фильтра устанавливается весь каталог. `--skill` выбирает один навык, `--implementation` выбирает вид.

```powershell
uv run vibe-osint install-skills codex --workspace C:/projects/research --skill gansar-snapshot-resume-diff
uv run vibe-osint install-skills claude-code --workspace C:/projects/research --implementation instrumental
uv run vibe-osint install-skills hermes --implementation methodological
uv run vibe-osint export-skills ./portable-skills
```

Для агента с MCP есть `discover_components` с фильтрами и пагинацией и `read_public_skill` с полной инструкцией. Установщик кладёт файлы в каталоги навыков. Подключение MCP-серверов и ключи внешних сервисов настраиваются в самом агенте. [Codex](integrations/codex/README.md), [Claude Code](integrations/claude-code/README.md), [Hermes](integrations/hermes/README.md), [Open WebUI](integrations/open-webui/README.md), [Python-фреймворки](integrations/agent-frameworks/README.md).

## Granger-Skills 1.1

Отдельный пакет из 61 навыка и 12 самостоятельных промптов. Помогает сверять выгрузки Telegram и FunStat, проверять гипотезы GEOINT, разбирать доказательные графы и сравнивать балансы Gansar до последнего wei.

В Hermione откройте **Расширения → Навыки → Импорт из каталога**, выберите папку нужного `SKILL.md` из каталога пакета и включите его. Для Codex, Claude Code или Hermes запустите из корня репозитория:

```powershell
uv sync --extra mcp
uv run python Granger-Skills/pack.py install codex
uv run python Granger-Skills/pack.py install claude-code
uv run python Granger-Skills/pack.py install hermes
```

Выберите команду своего агента. Чтобы установить один навык, добавьте `--skill <id>`. [Инструкция и настройка MCP](Granger-Skills/README.md) · [Каталог навыков](Granger-Skills/catalog.yaml) · [Hard-Prompts](Granger-Skills/Hard-Prompts/README.md) · [Результаты тестирования](Granger-Skills/evaluation/V1.1.md).

[Провайдеры](catalogs/providers.yaml), [инструменты](catalogs/tools.yaml), [серверы MCP](catalogs/mcp-servers.yaml), [пример живого дела](examples/blockchain-case.json) и [результаты проверок](docs/integration-status.md).
