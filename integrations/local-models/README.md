# Ollama, LM Studio и llama.cpp

Запустите локальный сервер модели с OpenAI-compatible API. Для Ollama используйте `http://127.0.0.1:11434/v1`. Для LM Studio используйте `http://127.0.0.1:1234/v1` или порт, который отображается в настройках его локального сервера.

Для llama.cpp запустите `llama-server` с моделью GGUF и укажите его loopback-адрес. Включите `--jinja`, если используемый шаблон модели реализует вызовы функций.

```powershell
$env:VIBE_LLM_BASE_URL = "http://127.0.0.1:11434/v1"
$env:VIBE_LLM_MODEL = "идентификатор-установленной-модели"
uv run vibe-osint llm-check
uv run vibe-osint suggest requests
```

`llm-check` проверяет имя и аргументы функции в ответе модели. Для планирования `investigate-chain --llm` и вопросов `suggest` сервер должен поддерживать `response_format` с JSON Schema. `suggest` принимает только вопросы с существующими ID наблюдений. Планирование и вызов функций проверяются отдельно. [Результаты Qwen и SmolLM2](../../docs/integration-status.md).

См. [совместимость Ollama](https://docs.ollama.com/api/openai-compatibility) и [совместимость LM Studio](https://lmstudio.ai/docs/developer/openai-compat).
