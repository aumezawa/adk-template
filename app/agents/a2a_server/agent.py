"""
a2a_server/agent.py

version : 1.0.0
author  : aumezawa
"""

from __future__ import annotations

from a2a.types import AgentCapabilities, AgentCard, AgentProvider, AgentSkill
from google.adk.a2a.utils.agent_to_a2a import to_a2a
from google.adk.agents.llm_agent import LlmAgent

agnet_capabilities = AgentCapabilities(
    # Optional Parameters
    streaming=False,
    push_notifications=False,
    extensions=None,
    state_transition_history=False,
)

agent_provider = AgentProvider(
    # Requried Parameters
    url="http://localhost",
    organization="aumezawa",
)

agnet_skill_qanda = AgentSkill(
    # Requried Parameters
    id="answer_questions",
    name="Returns answers for user questions",
    description="A helpful assistant for user questions",
    tags=["ask", "question"],
    # Optional Parameters
    examples=["What is 'ADK'?", "How can I get Tokyo station from Sapporo station?"],
    input_modes=None,
    output_modes=None,
    security=None,
)


agent_card = AgentCard(
    # Requried Parameters
    name="Assistant agent",
    description="A helpful assistant for user questions",
    url="http://localhost:8001",
    version="1.0.0",
    capabilities=agnet_capabilities,
    default_input_modes=["text"],
    default_output_modes=["text"],
    skills=[agnet_skill_qanda],
    # Optinal Parameters
    protocol_version="0.3.0",
    preferred_transport="HTTP+JSON",
    additional_interfaces=None,
    provider=agent_provider,
    documentation_url=None,
    security_schemes=None,
    security=None,
    supports_authenticated_extended_card=False,
    icon_url=None,
)

root_agent = LlmAgent(
    model="gemini-2.5-flash-lite",
    name="root_agent",
    description="A helpful assistant for user questions",
    instruction="Answer user questions to the best of your knowledge",
)

a2a_app = to_a2a(root_agent, port=8001, agent_card=agent_card)
