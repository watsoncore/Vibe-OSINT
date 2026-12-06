# Gansar API и MCP

REST-сервис Vibe-OSINT использует пакет Gansar из ревизии `51fc1c478db055a53dee253e8bc28b42ef6b9d7f`. Для этого создайте отдельное окружение, в котором установлены Vibe-OSINT и Gansar.

```powershell
uv venv --python 3.12 .venv-gansar
uv pip install --python .venv-gansar/Scripts/python.exe ".[api]" "crypto-osint @ git+https://github.com/watsoncore/Gansar.git@51fc1c478db055a53dee253e8bc28b42ef6b9d7f" "selectolax<1"
.venv-gansar/Scripts/python.exe -m uvicorn vibe_osint.gansar_api:api --host 127.0.0.1 --port 8765
```

Для ответа `ready` API проверяет доступность импортов Gansar. Доступность обозревателя проверяется при запросе адреса. Операции документированы в [OpenAPI](../../schemas/gansar-openapi.json).

Ограничение `selectolax<1` поддерживает штатную команду `gansar --help` в этом же окружении. Указанная ревизия Gansar импортирует Modest HTML-парсер, который отключён в selectolax 1.x.

```powershell
Invoke-RestMethod http://127.0.0.1:8765/health
Invoke-RestMethod http://127.0.0.1:8765/v1/chains
uv run --extra mcp vibe-gansar-mcp
```

`vibe-gansar-mcp` запускается агентом как stdio-сервер. В фоне должен работать REST API. Переменная `VIBE_GANSAR_API_URL` переопределяет `http://127.0.0.1:8765`.

Через CLI Vibe-OSINT сохраните тот же запрос в дело.

```powershell
uv run vibe-osint run blockchain-wallet-research 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa --case btc
uv run vibe-osint run bitcoin-transaction-history 1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa --case btc --limit 5
uv run vibe-osint report btc --format graph
```

Отчёт API обслуживает только Bitcoin mainnet. Признак `partial` отражает ограничение истории или частичный ответ обозревателя. Одна коллекция охватывает до 100 недавних транзакций, `next_offset` продолжает текущее окно. При новых транзакциях страницы могут сдвигаться, поэтому сравнивайте txid. История по нескольким сетям, сервисные метки, трассировка и отдельный экспорт отчёта Gansar остаются в бэклоге.

Сервис предназначен для локального сетевого интерфейса. Он обрабатывает два одновременных сбора. При смене адреса прослушивания доступ контролирует внешний прокси или сетевой контур оператора.
