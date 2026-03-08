"""
mcp_client/agent.py

version : 1.0.0
author  : aumezawa
"""

from __future__ import annotations

from google.adk.agents.llm_agent import LlmAgent
from google.adk.tools.mcp_tool import MCPToolset, StreamableHTTPConnectionParams

root_agent = LlmAgent(
    name="mcp_client_agent",
    description="A helpful assistant for user questions.",
    model="gemini-2.5-flash-lite",
    instruction="Answer user questions with tools.",
    tools=[
        MCPToolset(  # type: ignore[no-untyped-call]
            connection_params=StreamableHTTPConnectionParams(
                url="http://localhost:3000/mcp/",
            ),
        ),
    ],
)
