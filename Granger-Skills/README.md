# Granger-Skills 1.1

Практический набор из **61 навыка и 12 самостоятельных промптов** для Hermione и читателей Solvnox Project. Берите один навык под конкретный вопрос: почему расходятся источники, переживает ли граф удаление узла, можно ли связать депозит с расчётом, какой период действительно покрывает выгрузка. [Сравнение с 1.0, контрольные дела и исходные ответы](evaluation/V1.1.md).

В 1.1 каждый `SKILL.md` содержит компактное ядро с входом, методом проверки, расчётами и критерием вывода. Оно целиком передаётся модели. Подробные Hard-Prompts предназначены для самостоятельного использования. Скопируйте нужный промпт и приложите исходный материал. [Все 12 Hard-Prompts](Hard-Prompts/README.md).

## Hermione в Granger-OSINT

1. Сохраните локальную копию репозитория. Откройте **Расширения → Навыки → Импорт из каталога**.
2. Выберите папку конкретного навыка внутри [skills](skills/), где лежит `SKILL.md`. Откройте импортированный навык и включите его.
3. В запросе укажите ID навыка или его фразу активации и добавьте фактическую задачу. Например, «`granger-balance-reconciliation`: сравни два баланса Ethereum из приложенных снимков на одном блоке».
4. Используйте **«Глубокий ответ»**, если задача требует нескольких вызовов. Проверьте фактически активированные навыки и доступные инструменты в журнале.

Импорт с GitHub принимает ссылку на **папку конкретного навыка** или на его `SKILL.md`. Ссылки на каждый файл есть в каталоге ниже. Кнопка импорта 33 встроенных Vibe-навыков использует собственный манифест приложения.

Проверенный SkillsManager держит до **48** импортированных навыков, выбирает до **3** активных и передаёт до **5 000** символов от одного навыка и **9 500** суммарно. При совпадении имени или триггера ранг повышается. Иначе отбор использует слова описания. Импортированные версии изначально выключены. При переходе с 1.0 обновите навык по тому же источнику и включите его снова. SkillsManager передаёт тело выбранного файла. Дополнительные инструкции с диска можно приложить к запросу вручную. Поле инструментов описывает зависимости, доступ определяется реестром.

## Откуда берутся данные

| Задача | Что понадобится |
|---|---|
| Telegram, FunStat и SOCMINT | Файл Telegram Desktop JSON или HTML, полученная выгрузка FunStat, публичные записи или фрагмент с указанием фильтра. У FunStat берите фактические колонки файла. В пакете есть синтетическая модель среза, а формат конкретного файла проверяется перед анализом. `evidence_get` открывает собранное наблюдение по ID, `web_read` читает подходящую публичную страницу. |
| GEOINT | Разрешённый кадр публичного объекта, доступные карты и датированные эталоны. Встроенные `visual_geoint`, `geoint_research`, `map_panoramax` помогают собрать наблюдения. В окне GEOINT Browser Agent `map_observe` управляет картой MapLibre. Panoramax `street_open`, `street_rotate`, `street_set_fov`, `street_observe` и `street_get_metadata` относятся к открытой сцене. `panorama_view` принимает угол относительно панорамы. Компасный угол нужен отдельно и зависит от метаданных. |
| Блокчейн | Встроенный `blockchain_gansar` или отдельный Gansar 0.4.1 с сохранённым снимком. Сначала фиксируйте сеть, окно, состояние поставщика и точный идентификатор. Для сверки сумм используйте целые строки и `int`/BigInt либо Decimal из исходной строки. В Vibe доступны маршруты REST и обычный MCP. [Контракты API](../integrations/gansar/README.md). |
| Graph 3.1 | Инспектор показывает сведения об объекте, тип и происхождение связи. `evidence_graph` и `evidence_get` читают доступные данные дела. Центральность, разбиение сообществ и сравнение с нулевой моделью требуют отдельного вычисления по таблице рёбер, например в NetworkX. Привязывайте рассчитанный результат к исходным рёбрам и параметрам. |
| Большие наборы | Локальный Python, SQLite или DuckDB для потокового чтения, индекса, точных вычислений и контрольной выборки. Модели передавайте схему, своды и небольшие фрагменты с путём к каждой записи. Оставляйте hashes, фильтры, seed и диапазоны обработки для повторного прогона. |

### Снимки Gansar через Hermione MCP

Обычные серверы Vibe 0.3.0 и Gansar обнаруживаются в Hermione, но в проверенной сборке их инструменты не проходят фильтр контракта MCP. Для чтения уже собранного снимка здесь есть [отдельный stdio-сервер](gansar_read_mcp.py). Он публикует три ограниченные операции: `get_gansar_capabilities`, `get_gansar_snapshot` и `get_gansar_section`.

1. Запустите [Gansar API](../integrations/gansar/README.md) и сохраните ID снимка.
2. В Hermione добавьте подключение MCP типа **stdio**. Команда — абсолютный путь к Python Vibe из `.venv/Scripts/python.exe`. Первый аргумент — абсолютный путь к `Granger-Skills/gansar_read_mcp.py`. При другом порте добавьте `--api-url` и адрес локального Gansar.
3. Подключитесь, затем разрешите нужные операции. Приложите ID снимка. Агент получает имена операций из реестра этого подключения. Для нового сбора используйте встроенный `blockchain_gansar` либо REST отдельно.

### Точные расчёты

Подключите [calculations_mcp.py](calculations_mcp.py) так же, как сервер чтения Gansar. В первом аргументе укажите абсолютный путь к скрипту, подключитесь и разрешите `calculate_public_analysis`. Он принимает `operation` и строку `records_json`. Для вычислений доступны `integer_difference`, `decimal_difference`, `integer_bounds`, `temporal_paths`, `graph_degrees`, `duplicates`, `robust_summary` и `evidence_ids`. Графовые обходы возвращают флаг `truncated`, а `duplicates` находит повтор ключа и версии: перед объединением сверьте содержание.

```powershell
'{"left":"3000000000000000812","right":"3000000000000000815"}' |
  uv run python Granger-Skills/calculations.py integer_difference
```

Для календарных рёбер передавайте ISO-время с зоной или единую целочисленную шкалу строками. При отсутствии вычислителя укажите, какие числа и маршруты остались непроверенными. Для произвольных больших файлов используйте потоковый SQL/Python. MCP принимает ограниченный набор выбранных строк.

## Codex, Claude Code и Hermes

Из корня Vibe-OSINT выполните `uv sync --extra mcp`. Установщик подготовит стандартный Agent Skills frontmatter и положит каталог в нужное место. По умолчанию устанавливается весь пакет. `--skill` выбирает один ID, `--category` — одно направление.

```powershell
uv run python Granger-Skills/pack.py install codex --skill granger-balance-reconciliation
uv run python Granger-Skills/pack.py install claude-code --category graph
uv run python Granger-Skills/pack.py install hermes --category data
```

`--workspace` указывает другой проект Codex/Claude или директорию профиля Hermes. В отдельном проекте первые два пути заканчиваются на `.agents/skills` и `.claude/skills`. Для Hermes используется `HERMES_HOME` или путь профиля по умолчанию. [Формат Agent Skills](https://agentskills.io/specification).

При обновлении с 1.0 перенесите каталоги старых навыков в резервную папку вне каталога навыков агента, затем запустите установку 1.1. Если файлы менялись вручную, сохраните и перенесите нужные правки. Установщик сохраняет существующие `SKILL.md` при несовпадении содержимого.

Для Granger активная модель и подходящие инструменты зависят от подключения. DeepSeek обработал контрольный текст через штатный шлюз, Gemini Vision вернул структурированные наблюдения по синтетическому изображению. Ollama в Granger использует отдельный локальный клиент. Сравнительный локальный тест выполнен через llama.cpp. Маленькая модель может назвать правильный источник и ошибиться в вычитании на соседних строках, поэтому критичные вычисления перепроверяйте по исходным целым.

## Каталог

[Каталог YAML](catalog.yaml) содержит ID, версии, описания и пути к файлам. Его можно пересобрать командой `uv run python Granger-Skills/pack.py catalog --format yaml`.

### SOCMINT

- [Communication Pattern Analysis](skills/socmint/granger-communication-pattern-analysis/SKILL.md). Найти смену схемы коммуникации по наблюдаемым типам сообщений и задержкам.
- [Community Interaction Analysis](skills/socmint/granger-community-interaction-analysis/SKILL.md). Выявить устойчивые взаимодействия публичных сообществ с поправкой на объём и видимость.
- [Conversation Structure Analysis](skills/socmint/granger-conversation-structure-analysis/SKILL.md). Восстановить перенос обсуждения между ветками по reply-связям и отличить его от повторной публикации.
- [Coordinated Activity Detection](skills/socmint/granger-coordinated-activity-detection/SKILL.md). Выявить повторяемую синхронизацию публичных публикаций организаций и проверить обычные причины совпадений.
- [Cross-Source Content Comparison](skills/socmint/granger-cross-source-content-comparison/SKILL.md). Сопоставить две опубликованные версии и локализовать изменения фактов, структуры и редакции.
- [Historical Content Comparison](skills/socmint/granger-historical-content-comparison/SKILL.md). Реконструировать изменение материала между датированными снимками с учётом архивного охвата.
- [Public Narrative Correlation](skills/socmint/granger-public-narrative-correlation/SKILL.md). Проверить распространение публичного утверждения и различить независимое подтверждение и общий первоисточник.
- [Contradiction Detection](skills/socmint/granger-socmint-contradiction-detection/SKILL.md). Отличить несовместимые публичные утверждения от расхождений периода, определения и источника.
- [Large Dataset Anomaly Detection](skills/socmint/granger-socmint-large-dataset-anomaly/SKILL.md). Найти аномальный эпизод в большой истории канала с поправкой на сегмент и покрытие.
- [Telegram Export Analysis](skills/socmint/granger-telegram-export-analysis/SKILL.md). Восстановить структуру выгрузки Telegram и отделить эпизоды от пропусков экспорта.
- [Temporal Activity Analysis](skills/socmint/granger-temporal-activity-analysis/SKILL.md). Обнаружить изменение расписания публикаций с контролем часового пояса, выходных и неполных дат.
- [Topic Evolution](skills/socmint/granger-topic-evolution/SKILL.md). Измерить изменение повестки по сопоставимым темам, источникам и периодам с проверкой изменения словаря.

### GEOINT

- [Architectural Feature Comparison](skills/geoint/granger-architectural-feature-comparison/SKILL.md). Сверить публичные сооружения по конструктивным модулям, перестройкам и соседнему контексту.
- [Environmental Feature Analysis](skills/geoint/granger-environmental-feature-analysis/SKILL.md). Проверить, является ли видимая природная граница устойчивой особенностью либо эффектом погоды и сезона.
- [Geographic Hypothesis Generation](skills/geoint/granger-geographic-hypothesis-generation/SKILL.md). Построить несколько географических гипотез для публичного объекта из независимых групп признаков.
- [Geographic Hypothesis Verification](skills/geoint/granger-geographic-hypothesis-verification/SKILL.md). Проверить заявленное место публичной сцены тестами на исключение и определить точность итоговой геометрии.
- [Historical Landscape Comparison](skills/geoint/granger-historical-landscape-comparison/SKILL.md). Ограничить период изменения публичного ландшафта по совмещённым картам и датированным снимкам.
- [Mountain and Terrain Analysis](skills/geoint/granger-mountain-terrain-analysis/SKILL.md). Проверить горный силуэт по порядку вершин, относительным углам и профилю видимости.
- [Panorama Comparison](skills/geoint/granger-panorama-comparison/SKILL.md). Сверить публичный кадр с лицензированной панорамой по нескольким управляемым ракурсам.
- [Public Landmark Evidence Fusion](skills/geoint/granger-public-landmark-evidence-fusion/SKILL.md). Объединить независимые визуальные, картографические и исторические свидетельства о публичном ориентире.
- [Satellite Imagery Analysis](skills/geoint/granger-satellite-imagery-analysis/SKILL.md). Различить устойчивое изменение поверхности и артефакт сенсора на сравнимых спутниковых сценах.
- [Spatial Contradiction Detection](skills/geoint/granger-spatial-contradiction-detection/SKILL.md). Найти геометрически невозможные сочетания точки, направления, высоты и наблюдаемого порядка объектов.
- [Visual Landmark Analysis](skills/geoint/granger-visual-landmark-analysis/SKILL.md). Сопоставить публичный ориентир по устойчивой геометрии, взаимным положениям и нескольким эпохам.

### BLOCKCHAIN

- [Asset Movement Reconstruction](skills/blockchain/granger-asset-movement-reconstruction/SKILL.md). Восстановить наблюдаемые входы, выходы и изменение остатка актива по периодам и адресным ролям.
- [Balance Reconciliation](skills/blockchain/granger-balance-reconciliation/SKILL.md). Сверить точные балансы на одной высоте и разложить остаток по подтверждаемым причинам.
- [Circular Fund Flow Detection](skills/blockchain/granger-circular-fund-flow-detection/SKILL.md). Проверить временно допустимый возврат актива в направленном графе операций.
- [Contract Interaction Analysis](skills/blockchain/granger-contract-interaction-analysis/SKILL.md). Определить вызов публичного контракта и какие наблюдаемые эффекты исполнились.
- [Cross-Chain Evidence Analysis](skills/blockchain/granger-cross-chain-evidence-analysis/SKILL.md). Связать публичные операции двух сетей по проверяемому сообщению моста и состоянию расчёта.
- [Multi-Hop Transaction Analysis](skills/blockchain/granger-multi-hop-transaction-analysis/SKILL.md). Проверить многошаговый маршрут актива и локализовать звенья, которые остаются гипотезами.
- [NFT Lifecycle Analysis](skills/blockchain/granger-nft-lifecycle-analysis/SKILL.md). Реконструировать жизненный цикл NFT с отдельными событиями выпуска, передачи, листинга и продажи.
- [On-Chain Evidence Verification](skills/blockchain/granger-on-chain-evidence-verification/SKILL.md). Проверить ончейн-утверждение по канонической записи, статусу и независимому по происхождению источнику.
- [Temporal Transaction Correlation](skills/blockchain/granger-temporal-transaction-correlation/SKILL.md). Сверить последовательность и задержки ончейн-событий при разных часах, финальности и точности времени.
- [Token Flow Correlation](skills/blockchain/granger-token-flow-correlation/SKILL.md). Сопоставить движения токена по каноническому контракту, единицам и событиям исполнения.
- [Transaction Graph Analysis](skills/blockchain/granger-transaction-graph-analysis/SKILL.md). Построить проверяемый мультиграф транзакций с сохранением вызовов, повторных рёбер и источников.
- [Transaction Pattern Analysis](skills/blockchain/granger-transaction-pattern-analysis/SKILL.md). Проверить повторяемый класс ончейн-операций по исполнению, ролям и покрытию.
- [Wallet Activity Anomalies](skills/blockchain/granger-wallet-activity-anomalies/SKILL.md). Найти необычные изменения активности кошелька с поправкой на покрытие источников.

### GRAPH

- [Bridge Node Detection](skills/graph/granger-bridge-node-detection/SKILL.md). Проверить, действительно ли удаление узла разрывает наблюдаемые связи между частями графа.
- [Centrality Analysis](skills/graph/granger-centrality-analysis/SKILL.md). Измерить разные формы центральности и отличить влияние от артефакта степени или источника.
- [Circular Relationships](skills/graph/granger-circular-relationships/SKILL.md). Различить замкнутые отношения одинаковой семантики и циклы, появившиеся при смешении типов рёбер.
- [Community Structure](skills/graph/granger-community-structure/SKILL.md). Проверить устойчивость сообществ графа к периоду, направлению и выбору алгоритма.
- [Evidence Graph Validation](skills/graph/granger-evidence-graph-validation/SKILL.md). Проверить типы, направления и ссылки происхождения у критичных рёбер доказательного графа.
- [Graph Contradiction Analysis](skills/graph/granger-graph-contradiction-analysis/SKILL.md). Найти несовместимые утверждения о связях после учёта направления, времени и тождества узлов.
- [Hidden Structural Patterns](skills/graph/granger-hidden-structural-patterns/SKILL.md). Выделить структуру графа, которая сохраняется после поправки на степени и источники наблюдений.
- [Multi-Layer Graph Analysis](skills/graph/granger-multi-layer-graph-analysis/SKILL.md). Сопоставить разные слои графа с сохранением отдельных сущностей и типов связей.
- [Relationship Confidence Assessment](skills/graph/granger-relationship-confidence-assessment/SKILL.md). Оценить силу связи по точному источнику, независимости, свежести и альтернативному объяснению.
- [Repeated Subgraph Detection](skills/graph/granger-repeated-subgraph-detection/SKILL.md). Найти повторные локальные мотивы с учётом ролей, зависимости повторов и частоты случайного появления.
- [Temporal Graph Analysis](skills/graph/granger-temporal-graph-analysis/SKILL.md). Восстановить динамику графа и достижимость с учётом времени появления и окончания связей.

### DATA

- [Analytical Blind Spot Detection](skills/data/granger-analytical-blind-spot-detection/SKILL.md). Найти, для каких групп и гипотез исследование не имеет наблюдаемости, и оценить влияние на вывод.
- [Contradiction Mapping](skills/data/granger-contradiction-mapping/SKILL.md). Разложить карту конфликтов по определениям, времени и линиям происхождения для точечной проверки.
- [Cross-Dataset Reconciliation](skills/data/granger-cross-dataset-reconciliation/SKILL.md). Свести два набора по точным ключам и показать причины остатка без скрытых потерь many-to-many.
- [Data Normalization](skills/data/granger-data-normalization/SKILL.md). Унифицировать значения для сравнения и сохранить полностью прослеживаемые преобразования.
- [Dataset Profiling](skills/data/granger-dataset-profiling/SKILL.md). Описать наблюдаемую совокупность, размеры, распределения и границы покрытия большой выгрузки.
- [Duplicate Detection](skills/data/granger-duplicate-detection/SKILL.md). Отличить повторную запись, обновление и два похожих события при слиянии выгрузок.
- [Evidence Extraction](skills/data/granger-evidence-extraction/SKILL.md). Выделить проверяемые наблюдения из CSV, JSON, HTML, TXT и отчётов с сохранением точного указателя.
- [Hierarchical Summarization](skills/data/granger-hierarchical-summarization/SKILL.md). Свести большой корпус по уровням с обратимой привязкой к исходным строкам и редким исключениям.
- [Incremental Analysis](skills/data/granger-incremental-analysis/SKILL.md). Возобновить исследование после обновления набора с учётом поздних данных, правок и переобработки.
- [Long-Context Dataset Analysis](skills/data/granger-long-context-dataset-analysis/SKILL.md). Разобрать набор размером больше контекста без потери глобальных ключей, исключений и подтверждений.
- [Missing Data Analysis](skills/data/granger-missing-data-analysis/SKILL.md). Различить нулевые значения, подавленные значения и отсутствие наблюдения, измерить влияние пропусков.
- [Schema Discovery](skills/data/granger-schema-discovery/SKILL.md). Восстановить наблюдаемую схему полуструктурированной выгрузки и локализовать несовместимые версии.
- [Statistical Anomaly Detection](skills/data/granger-statistical-anomaly-detection/SKILL.md). Проверить выбросы относительно устойчивой базы и отличить ошибку ввода от реального изменения.
- [Temporal Correlation](skills/data/granger-temporal-correlation/SKILL.md). Проверить лаг между рядами с учётом часовых зон, сезонности, смещения покрытия и ложных совпадений.
