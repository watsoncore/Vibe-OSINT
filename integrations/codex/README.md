# Codex

Установите инструменты с `uv sync --extra mcp`. Добавьте блоки из [config.toml](config.toml) в `~/.codex/config.toml`, подставив реальные пути к исполняемым файлам. Чтобы случайно не создать дело в каталоге текущей сессии, задайте абсолютный `VIBE_DATA_DIR` перед запуском. Проверку загрузки выполните через `codex mcp list`.

Для установки конкретного навыка выполните `vibe-osint export-skills .agents/skills --skill wallet-balance-intelligence` из рабочего проекта. В агенте начните с `discover_components` и `gansar_capabilities`. Перед первым запросом Gansar запустите [его REST API](../gansar/README.md).

См. [документацию Codex по MCP](https://learn.chatgpt.com/docs/extend/mcp?surface=cli).
