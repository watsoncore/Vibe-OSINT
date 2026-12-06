# Hermes Agent

После `uv sync --extra mcp` добавьте серверы из [config.yaml](config.yaml) в `config.yaml` профиля Hermes. В Windows каталог по умолчанию находится в `%LOCALAPPDATA%/hermes`. Проверьте пути к двум исполняемым файлам. Для Gansar [запустите API](../gansar/README.md) перед первым вызовом. API-ключи задайте в окружении процесса Hermes и проверьте, что они передаются серверу.

`vibe-osint install-skills hermes` устанавливает каталог в профиль Hermes. Для другого профиля задайте `HERMES_HOME` или передайте его путь через `--workspace`. `hermes skills list` показывает загруженные навыки, а `hermes mcp test vibe_osint` и `hermes mcp test vibe_gansar` проверяют подключение обоих серверов. Для сценария с Gansar вызовите `research_public_address` с адресом и сетью, затем `get_case_report` для того же дела.

См. [настройку Hermes MCP](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp).
