# Claude Code

Установите зависимости с `uv sync --extra mcp`, скопируйте пример [mcp.json](mcp.json) в `.mcp.json` рабочего проекта и обновите пути. Поддерживаемые оболочки передают переменные окружения при запуске Claude Code. Проверьте регистрацию через `claude mcp list` и подтвердите загрузку проекта средствами Claude Code.

Для совместимого frontmatter используйте `vibe-osint export-skills .claude/skills` в каталоге проекта. Для первого вызова используйте `run_public_research` для `github-repository-record` с входом `{"value":"psf/requests"}`. Сети и разделы Gansar доступны через `gansar_capabilities`.

См. [документацию Claude Code по MCP](https://code.claude.com/docs/en/mcp).
