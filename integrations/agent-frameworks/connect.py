"""Adapters and a model-free smoke check for the shared Vibe-OSINT MCP servers."""

from __future__ import annotations

import argparse
import asyncio
import os
import sys
from collections.abc import Iterator
from contextlib import contextmanager
from typing import TypedDict

SERVER_MODULES = {
    "vibe_osint": "vibe_osint.mcp_server",
    "vibe_gansar": "vibe_osint.gansar_mcp",
}
FORWARDED_VARIABLES = (
    "VIBE_DATA_DIR",
    "VIBE_GANSAR_API_URL",
    "VIBE_GITHUB_TOKEN",
    "BRAVE_API_KEY",
    "TGSTAT_API_TOKEN",
)


def connection(server: str) -> dict:
    return {
        "command": sys.executable,
        "args": ["-m", SERVER_MODULES[server]],
        "env": {name: os.environ[name] for name in FORWARDED_VARIABLES if name in os.environ},
    }


async def langchain_tools():
    from langchain_mcp_adapters.client import MultiServerMCPClient

    client = MultiServerMCPClient(
        {server: {"transport": "stdio", **connection(server)} for server in SERVER_MODULES}
    )
    return await client.get_tools()


async def llamaindex_tools():
    from llama_index.tools.mcp import BasicMCPClient, McpToolSpec

    tools = []
    for server in SERVER_MODULES:
        params = connection(server)
        client = BasicMCPClient(params["command"], args=params["args"], env=params["env"])
        tools.extend(await McpToolSpec(client=client).to_tool_list_async())
    return tools


def pydantic_toolsets():
    from fastmcp.client.transports import StdioTransport
    from pydantic_ai.mcp import MCPToolset

    return {
        server: MCPToolset(StdioTransport(**connection(server)), id=server)
        for server in SERVER_MODULES
    }


@contextmanager
def crewai_tools() -> Iterator[list]:
    from crewai_tools import MCPServerAdapter
    from mcp import StdioServerParameters

    with MCPServerAdapter(
        [StdioServerParameters(**connection(server)) for server in SERVER_MODULES]
    ) as tools:
        yield tools


def autogen_workbench(server: str):
    from autogen_ext.tools.mcp import McpWorkbench, StdioServerParams

    return McpWorkbench(StdioServerParams(**connection(server)))


class GraphState(TypedDict, total=False):
    capabilities: object
    evidence: object


REPOSITORY_REQUEST = {
    "skill": "github-repository-record",
    "inputs": {"value": "psf/requests"},
    "case": "framework-probe",
}


async def langgraph_workflow():
    from langgraph.graph import END, START, StateGraph

    tools = {tool.name: tool for tool in await langchain_tools()}

    async def capability_step(_: GraphState) -> GraphState:
        return {"capabilities": await tools["gansar_capabilities"].ainvoke({})}

    async def evidence_step(_: GraphState) -> GraphState:
        return {"evidence": await tools["run_public_research"].ainvoke(REPOSITORY_REQUEST)}

    graph = StateGraph(GraphState)
    graph.add_node("capabilities", capability_step)
    graph.add_node("evidence", evidence_step)
    graph.add_edge(START, "capabilities")
    graph.add_edge("capabilities", "evidence")
    graph.add_edge("evidence", END)
    return graph.compile()


async def probe(host: str) -> None:
    if host == "langchain":
        tools = {tool.name: tool for tool in await langchain_tools()}
        cap = await tools["gansar_capabilities"].ainvoke({})
        result = await tools["run_public_research"].ainvoke(REPOSITORY_REQUEST)
    elif host == "langgraph":
        graph = await langgraph_workflow()
        state = await graph.ainvoke({})
        cap, result = state["capabilities"], state["evidence"]
    elif host == "llamaindex":
        tools = {tool.metadata.name: tool for tool in await llamaindex_tools()}
        cap = await tools["gansar_capabilities"].acall()
        result = await tools["run_public_research"].acall(**REPOSITORY_REQUEST)
    elif host == "pydantic-ai":
        toolsets = pydantic_toolsets()
        async with toolsets["vibe_gansar"] as blockchain, toolsets["vibe_osint"] as research:
            cap = await blockchain.direct_call_tool("gansar_capabilities", {})
            result = await research.direct_call_tool("run_public_research", REPOSITORY_REQUEST)
    elif host == "autogen":
        async with (
            autogen_workbench("vibe_gansar") as blockchain,
            autogen_workbench("vibe_osint") as research,
        ):
            cap = await blockchain.call_tool("gansar_capabilities", {})
            result = await research.call_tool("run_public_research", REPOSITORY_REQUEST)
    else:
        with crewai_tools() as loaded:
            tools = {tool.name: tool for tool in loaded}
            cap = await asyncio.to_thread(tools["gansar_capabilities"].run)
            result = await asyncio.to_thread(tools["run_public_research"].run, **REPOSITORY_REQUEST)
    if "avalanche" not in str(cap) or "https://github.com/psf/requests" not in str(result):
        raise RuntimeError(f"{host} did not return the expected Gansar and GitHub observations")
    print(f"{host}: Gansar capabilities and GitHub evidence returned")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "host", choices=("langchain", "langgraph", "llamaindex", "pydantic-ai", "autogen", "crewai")
    )
    asyncio.run(probe(parser.parse_args().host))
