# Hermes Agent

После `uv sync --extra mcp` добавьте серверы из [config.yaml](config.yaml) в `config.yaml` профиля Hermes. В Windows каталог по умолчанию находится в `%LOCALAPPDATA%/hermes`. Проверьте пути к двум исполняемым файлам. Для Gansar [запустите API](../gansar/README.md) перед первым вызовом. API-ключи задайте в окружении процесса Hermes и проверьте, что они передаются серверу.

Скопируйте нужные папки с `SKILL.md` в каталог `skills` профиля. `hermes skills list` показывает загруженные навыки, а `hermes mcp test vibe_osint` и `hermes mcp test vibe_gansar` проверяют подключение обоих серверов. Для сценария с двумя шагами сначала выполните `github-repository-record` для `psf/requests`, затем `github-release-history` в том же деле. `get_case_report` выдаст наблюдения со ссылками на источники.

См. [настройку Hermes MCP](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp).
