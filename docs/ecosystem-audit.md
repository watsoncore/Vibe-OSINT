# Исследование экосистемы

## Agent Skills, серверы и каталоги

| Источник | Что пригодилось для интеграции |
|---|---|
| [Agent Skills](https://agentskills.io/specification), [agentskills/agentskills](https://github.com/agentskills/agentskills) | Соглашение `<name>/SKILL.md`, минимальный frontmatter и строковые метаданные. `vibe-osint export-skills` экспортирует проверяемые каталоги в этом формате |
| [Anthropic Skills](https://github.com/anthropics/skills), [OpenAI Skills](https://github.com/openai/skills) | Примеры упаковки специализированных задач, документации и вспомогательных скриптов. Собственные методы Vibe-OSINT используют свои источники и контракты |
| [Hermes Agent](https://github.com/NousResearch/hermes-agent) | Профильный каталог навыков, stdio MCP и отдельная команда диагностики соединений |
| [VoltAgent](https://github.com/VoltAgent/awesome-agent-skills), [Composio Skills](https://github.com/ComposioHQ/awesome-claude-skills) | Индексы сторонних методик для документов, данных, поиска и автоматизации. Ссылочные каталоги требуют проверки кода и лицензии каждой выбранной записи |
| [MCP Reference Servers](https://github.com/modelcontextprotocol/servers), [MCP Registry](https://github.com/modelcontextprotocol/registry), [Registry API](https://registry.modelcontextprotocol.io/) | Публичное обнаружение серверов и описание транспорта. Vibe-OSINT даёт типизированное обнаружение встроенных инструментов средствами `tools/list` и `discover_components` |
| [punkpeye](https://github.com/punkpeye/awesome-mcp-servers), [appcypher](https://github.com/appcypher/awesome-mcp-servers) | Кандидаты по цепочкам, веб-источникам и анализу документов. Каталог фиксирует выбранные серверы без автозапуска чужих пакетов |
| [Composio](https://github.com/ComposioHQ/composio) | Регистрация инструментов и SaaS-аутентификация. Актуален для отдельного слоя коннекторов с учётными записями |
| [OSINT Framework](https://github.com/lockfale/OSINT-Framework), [jivoi](https://github.com/jivoi/awesome-osint), [cipher387](https://github.com/cipher387/osint_stuff_tool_collection) | Таксономии публичных источников и переходов между исследовательскими задачами. Закладки сами по себе не подтверждают стабильный API |
| [Ph055a/OSINT](https://github.com/Ph055a/OSINT) | Проверенный в задании URL не открылся в веб-проверке |
| [Maigret](https://github.com/soxoj/maigret), [SpiderFoot](https://github.com/smicallef/spiderfoot), [Recon-ng](https://github.com/lanmaster53/recon-ng), [ProjectDiscovery](https://github.com/ProjectDiscovery) | Готовые семейства расширяемых инструментов, форматы отчётов и диспетчеризация модулей. Автозапуск разведки по инфраструктуре и агрегации личных досье не входит в этот пакет |

## Blockchain tools

| Кандидат | Доступ и данные | Решение |
|---|---|---|
| [Blockscout REST](https://docs.blockscout.com/devs/blockscout-api), [Blockscout MCP](https://github.com/blockscout/mcp-server) | Публичные индексы EVM-сетей, карточки адресов и токенов. У отдельных инстансов свои квоты. Существует собственный MCP-сервер | Использован контракт Ethereum REST с двумя специализированными навыками. Также описан публичный MCP-сервер в каталоге |
| [Blockstream Esplora](https://github.com/Blockstream/esplora/blob/master/API.md) | Bitcoin mainnet REST, блоки, txid и подтверждение. Публичный обозреватель поддерживает статус транзакции | Добавлен отдельный адаптер и навык подтверждения, проверены живым запросом |
| [Dune API](https://docs.dune.com/api-reference/overview/introduction) | SQL-запросы и сохранённые результаты по поддерживаемым наборам сетей, API-ключ и план аккаунта | Подходит для повторяемых агрегатов по точным запросам. В каталог исполняемых источников пока не добавлен |
| [Nansen API](https://docs.nansen.ai/) | Коммерческие метки и агрегаты, ресурсы по кошелькам и токенам. Сети и возможности зависят от endpoint и плана | Требует доступного ключа и проверки условий использования и вывода меток |
| [Arkham API](https://arkm.com/api) | Коммерческий API для сетевых данных и атрибуционных меток | Требует авторизованного доступа и проверки условий использования |
| [Blockchair API](https://github.com/Blockchair/Blockchair.Support/blob/master/API_DOCUMENTATION_EN.md) | Публичные данные нескольких цепочек, часть сценариев требует API-ключа. Gansar уже использует источники Blockchair | Штатный анализатор сохраняет его как один из источников. Независимость требует проверки происхождения совпадающих наблюдений |
| [Breadcrumbs](https://www.breadcrumbs.app/) | Интерфейс анализа транзакций и графов | Стабильный интеграционный контракт публичного API или MCP для этой сборки не подтверждён |

Реестры источников и навыков хранятся в `providers/registry.yaml` и `skills/catalog.yaml`. `catalogs/` содержит публикуемые представления, а также реестры инструментов, серверов и фреймворков. Сторонние плагины привязаны к документации и сохраняют статус проверки.

В расширенном каталоге исходный список инструментов использован как карта источников. SEC EDGAR, Companies House и GLEIF входят в методики сверки реестровых идентификаторов и юридических событий. Copernicus, NASA Worldview и OpenStreetMap используются для проверки географического контекста и дат съёмки. Blockchair и Blockscout дают контекст для ончейн-проверок, а материал из публичных бюллетеней сверяется с OSV, NVD и CISA KEV. Конкретный источник и критерий принятия наблюдения указаны в каждом навыке. [Исходники методик](../scripts/method_packs).

## Фреймворки

| Фреймворк | Подключение инструментов |
|---|---|
| [Hermes](https://hermes-agent.nousresearch.com/docs/user-guide/features/mcp), [Codex](https://learn.chatgpt.com/docs/extend/mcp?surface=cli), [Claude Code](https://code.claude.com/docs/en/mcp) | Локальные stdio-серверы и переносимые каталоги навыков |
| [Open WebUI](https://docs.openwebui.com/features/extensibility/plugin/tools/openapi-servers/open-webui/) | Нативный Gansar OpenAPI и один общий MCPO-мост для Vibe-OSINT |
| [LangChain MCP](https://reference.langchain.com/python/langchain-mcp-adapters) и LangGraph | Загрузка MCP Tools как структурированных вызовов. Пример графа сохраняет способность API и данные из кейса между двумя узлами |
| [LlamaIndex](https://developers.llamaindex.ai/python/framework-api-reference/tools/mcp/) | `BasicMCPClient` и `McpToolSpec` преобразуют MCP-контракт в FunctionTool |
| [Pydantic AI](https://pydantic.dev/docs/ai/mcp/client/) | MCPToolset поверх StdioTransport, с типами на стороне MCP |
| [CrewAI](https://docs.crewai.com/en/mcp/multiple-servers) | MCPServerAdapter объединяет два процесса и управляет жизненным циклом |
| [AutoGen](https://microsoft.github.io/autogen/stable/reference/python/autogen_ext.tools.mcp.html) | McpWorkbench предоставляет вызовы инструментов в рамках одного подключённого контекста |

Адаптеры и воспроизводимый пробный вызов для Python-фреймворков находятся в [integrations/agent-frameworks](../integrations/agent-frameworks/README.md).
