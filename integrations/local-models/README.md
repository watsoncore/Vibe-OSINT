# Ollama и LM Studio

Запустите локальный сервер модели с OpenAI-compatible API. Для Ollama используйте `http://127.0.0.1:11434/v1`. Для LM Studio используйте `http://127.0.0.1:1234/v1` или порт, который отображается в настройках его локального сервера.

```powershell
$env:VIBE_LLM_BASE_URL = "http://127.0.0.1:11434/v1"
$env:VIBE_LLM_MODEL = "идентификатор-установленной-модели"
uv run vibe-osint llm-check
uv run vibe-osint suggest requests
```

`llm-check` отправляет один тестовый запрос с функцией и проверяет имя и аргумент вызова. `suggest` отправляет ограниченные выдержки из уже сохранённого дела и принимает только вопросы со ссылками на существующие идентификаторы доказательств. Вопросы проверяет оператор. Для Gansar и других инструментов можно использовать MCP-совместимый хост с подключением к выбранной модели.

См. [совместимость Ollama](https://docs.ollama.com/api/openai-compatibility) и [совместимость LM Studio](https://lmstudio.ai/docs/developer/openai-compat).
