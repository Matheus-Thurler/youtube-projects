"""Agente mínimo para empacotar e publicar."""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

root_agent = Agent(
    model=MODEL,
    name="deploy_agent",
    description="Says hello.",
    instruction="Reply with a short friendly greeting.",
)
