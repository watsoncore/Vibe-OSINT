# Open WebUI

Для Gansar запустите [API](../gansar/README.md). В Open WebUI откройте настройки администратора, найдите Tools в разделе Integrations и добавьте OpenAPI server с адресом `http://127.0.0.1:8765` и путём `/openapi.json`. Возьмите адрес, доступный именно процессу Open WebUI. В контейнере локальный IP может обозначать сам контейнер.

Начните с `gansar_capabilities`. Затем вызовите `gansar_investigate_address` для публичного адреса в выбранной сети. Передайте возвращённый `snapshot_id` в `gansar_investigation_section` и откройте нужную страницу. Каждая запись содержит URL и состояние источника. Прежние инструменты Bitcoin доступны при запуске комбинированного API.

Для обычных публичных источников запустите MCP-сервер `vibe-osint-mcp` через мост MCPO из корня репозитория. В Open WebUI добавьте его как второй OpenAPI server.

```powershell
uvx mcpo --host 127.0.0.1 --port 8766 -- .venv/Scripts/vibe-osint-mcp.exe
```

Проверьте операцию `list_public_skills`. Передайте `github-repository-record` и `{"value":"psf/requests"}` в `run_public_research`. Модели Ollama и LM Studio можно подключить к Open WebUI на их OpenAI-compatible endpoints. Вызов инструментов зависит от выбранной модели. См. [подключение OpenAPI tool server](https://docs.openwebui.com/features/extensibility/plugin/tools/openapi-servers/open-webui/) и [типы инструментов Open WebUI](https://docs.openwebui.com/features/extensibility/plugin/tools/).
