# Python agent frameworks

The adapters in [connect.py](connect.py) use the two existing MCP servers. Start Gansar Agent API and set `VIBE_GANSAR_API_URL` when it runs on a non-default port. Set `VIBE_DATA_DIR` to an absolute path for the shared case ledger.

Install Vibe-OSINT with `pip install ".[mcp]"`. Add the package for the host being used.

| Host | Python distribution | Adapter |
|---|---|---|
| LangChain | `langchain-mcp-adapters` | `langchain_tools()` returns structured asynchronous tools |
| LangGraph | `langchain-mcp-adapters langgraph` | `langgraph_workflow()` compiles a capability and evidence graph |
| LlamaIndex | `llama-index-tools-mcp` | `llamaindex_tools()` returns FunctionTools |
| Pydantic AI | `pydantic-ai-slim[mcp]` | `pydantic_toolsets()` returns MCP toolsets |
| AutoGen | `autogen-ext[mcp]` | `autogen_workbench(server)` yields the host's MCP workbench |
| CrewAI | `crewai-tools[mcp]` | `crewai_tools()` registers both servers while its context is active |

```powershell
python integrations/agent-frameworks/connect.py langgraph
vibe-osint report framework-probe --format markdown
```

The probe makes a real Gansar capabilities request and a public GitHub repository lookup through the selected framework. The agent-side investigation tool can route bounded evidence collection from a shared case. The probe itself works without a model key.
