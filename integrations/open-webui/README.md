# Open WebUI

Для Gansar запустите [API](../gansar/README.md). В Open WebUI откройте настройки администратора, найдите Tools в разделе Integrations и добавьте OpenAPI server с адресом `http://127.0.0.1:8765` и путём `/openapi.json`. Возьмите адрес, доступный именно процессу Open WebUI. В контейнере локальный IP может обозначать сам контейнер.

Проверьте `gansar_get_supported_chains`, затем вызовите `gansar_analyze_address` для публичного Bitcoin mainnet адреса. Ответ показывает URL обозревателя и признак частичности.

Для обычных публичных источников запустите MCP-сервер `vibe-osint-mcp` через мост MCPO из корня репозитория. В Open WebUI добавьте его как второй OpenAPI server.

```powershell
uvx mcpo --host 127.0.0.1 --port 8766 -- .venv/Scripts/vibe-osint-mcp.exe
```

Проверьте операцию `list_public_skills`. Передайте `github-repository-record` и `{"value":"psf/requests"}` в `run_public_research`. Модели Ollama и LM Studio можно подключить к Open WebUI на их OpenAI-compatible endpoints. Вызов инструментов зависит от выбранной модели. См. [подключение OpenAPI tool server](https://docs.openwebui.com/features/extensibility/plugin/tools/openapi-servers/open-webui/) и [типы инструментов Open WebUI](https://docs.openwebui.com/features/extensibility/plugin/tools/).
