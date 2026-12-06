# Codex

Установите инструменты с `uv sync --extra mcp`. Добавьте блоки из [config.toml](config.toml) в `~/.codex/config.toml`, подставив реальные пути к исполняемым файлам. Чтобы случайно не создать дело в каталоге текущей сессии, задайте абсолютный `VIBE_DATA_DIR` перед запуском. Проверку загрузки выполните через `codex mcp list`.

Для установки конкретного навыка скопируйте его каталог с `SKILL.md` из [skills](../../skills) в `.agents/skills/` рабочего проекта. В агенте начните с `list_public_skills`, затем вызовите `run_public_research` с именем навыка `github-repository-record` и входом `{"value":"psf/requests"}`. Перед добавлением Gansar запустите [его REST API](../gansar/README.md).

См. [документацию Codex по MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).
