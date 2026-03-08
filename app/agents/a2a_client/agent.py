"""
a2a_client/agent.py

version : 1.0.0
author  : aumezawa
"""

from __future__ import annotations

from google.adk.agents.llm_agent import LlmAgent
from google.adk.agents.remote_a2a_agent import RemoteA2aAgent

sub_agent = RemoteA2aAgent(
    name="ask_agent",
    description="A helpful assistant for user questions",
    agent_card="http://localhost:3000/.well-known/agent-card.json",
)

root_agent = LlmAgent(
    name="a2a_client_agent",
    description="A helpful assistant for user questions.",
    model="gemini-2.5-flash-lite",
    instruction="Answer user questions with sub agents.",
    sub_agents=[sub_agent],
)
