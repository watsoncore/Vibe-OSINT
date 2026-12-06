# Gansar Agent API и MCP

Создайте отдельное окружение для Vibe-OSINT и Gansar 0.4.1. Этот запуск обслуживает API v2 и Bitcoin-маршруты v1 в одном локальном процессе.

```powershell
uv venv --python 3.12 .venv-gansar
uv pip install --python .venv-gansar/Scripts/python.exe ".[api]" "crypto-osint[api] @ git+https://github.com/watsoncore/Gansar.git@9bcd9e64340140a62d671db0e8d3e21d4eeee67d"
.venv-gansar/Scripts/python.exe -m playwright install chromium
.venv-gansar/Scripts/python.exe -m uvicorn vibe_osint.gansar_api:api --host 127.0.0.1 --port 8765
```

Для нового API в отдельной установке Gansar используйте штатную команду `gansar-api`. Документацию отдаёт `/docs`, спецификацию OpenAPI — `/openapi.json`. [Схема API v2](../../schemas/gansar-native-openapi.json) и [схема совместимости Bitcoin v1](../../schemas/gansar-openapi.json) доступны в репозитории.

| REST endpoint | MCP Tool | Назначение |
|---|---|---|
| `GET /health` | — | Готовность процесса |
| `GET /v2/capabilities` | `gansar_capabilities` | Динамический список сетей, секций и операций |
| `POST /v2/investigations` | `gansar_investigate_address` | Сбор одного ограниченного снимка |
| `GET /v2/investigations/{snapshot_id}` | `gansar_investigation` | Статус, покрытие источников и секции |
| `GET /v2/investigations/{snapshot_id}/sections/{section}` | `gansar_investigation_section` | Страницы балансов, транзакций, токенов, хронологии, контрагентов, меток, контрактов, путей и графа |
| `POST /v2/investigations/{snapshot_id}/resume` | `gansar_resume_investigation` | Продолжение сохранённого снимка с новым ID и ссылкой на родителя |
| `GET /v2/investigations/{snapshot_id}/export` | `gansar_export_snapshot` | Нативный отчёт Gansar в HTML или PDF |
| `POST /v2/batches` | `gansar_start_batch` | Пакет до восьми адресов в формате `{"investigations":[…]}` |
| `GET /v2/batches/{batch_id}` | `gansar_batch_status` | Отдельный результат или код ошибки для каждого адреса |
| `POST /v2/ens/resolve` | `gansar_resolve_ens` | Прямая запись ENS |
| `POST /v2/ton/nft` | `gansar_investigate_ton_nft` | Проверяемые on-chain наблюдения одного TON NFT |
| `GET /v1/chains` | `gansar_get_supported_chains` | Запасной маршрут для старого API. В новом API MCP сначала читает v2 |
| `GET /v1/bitcoin/addresses/{address}` | `gansar_analyze_address` | Bitcoin-сводка v1 |
| `GET /v1/bitcoin/addresses/{address}/transactions` | `gansar_get_transactions` | Bitcoin-страница v1 |

API v2 покрывает Bitcoin, Dogecoin, Ethereum, BNB Smart Chain, Polygon, Tron, TON, Solana, Arbitrum, Optimism и Avalanche. `partial` означает, что покрытие сбора ограничено. Раздел транзакций принимает `chain`, `direction`, `asset`, `limit` и `offset`.

Gansar держит до 24 снимков в `GANSAR_API_STATE_DIR` в течение 24 часов. Снимки доступны после перезапуска при том же пути к хранилищу. Статус очереди пакета хранится в процессе API. Для экспорта укажите `format=html` или `format=pdf` и `language=en` или `language=ru`. MCP сохраняет результат в `VIBE_DATA_DIR/gansar-exports` и возвращает размер, SHA-256 и абсолютный путь. Для PDF нужен Chromium из команды выше.

```powershell
Invoke-RestMethod http://127.0.0.1:8765/v2/capabilities
uv run vibe-osint run multi-chain-address-research 0x0000000000000000000000000000000000000000 --chains eth polygon --case chain
uv run vibe-osint investigate-chain 0x0000000000000000000000000000000000000000 --chain eth --case chain
uv run vibe-osint report chain --format graph
```

`vibe-gansar-mcp` запускается агентом как stdio-сервер. Переменная `VIBE_GANSAR_API_URL` переопределяет `http://127.0.0.1:8765`. Документация штатного API находится в [репозитории Gansar](https://github.com/watsoncore/Gansar/blob/main/docs/AGENT_API.md).
