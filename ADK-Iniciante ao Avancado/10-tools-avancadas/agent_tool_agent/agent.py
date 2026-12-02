"""AgentTool: um agente usado como tool por outro."""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import AgentTool

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

summary_agent = Agent(
    model=MODEL,
    name="summary_agent",
    description="Summarizes a text in one sentence.",
    instruction="Summarize the received text in one sentence.",
)

# diferente de sub_agents: a resposta volta para o root, que continua no controle
root_agent = Agent(
    model=MODEL,
    name="agent_tool_agent",
    instruction="When the user sends a text to summarize, call summary_agent and answer in Portuguese with its result.",
    tools=[AgentTool(agent=summary_agent)],
)
