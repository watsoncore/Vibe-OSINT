# Claude Code

Установите зависимости с `uv sync --extra mcp`, скопируйте пример [mcp.json](mcp.json) в `.mcp.json` рабочего проекта и обновите пути. Поддерживаемые оболочки передают переменные окружения при запуске Claude Code. Проверьте регистрацию через `claude mcp list` и подтвердите загрузку проекта средствами Claude Code.

Отдельные папки навыков можно переносить в `.claude/skills/`. Для первого вызова задайте дело и публичный идентификатор репозитория. Например, используйте `run_public_research` для `github-repository-record` с входом `{"value":"psf/requests"}`.

См. [документацию Claude Code по MCP](https://code.claude.com/docs/en/mcp).
