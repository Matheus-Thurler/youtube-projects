"""Agente mínimo para empacotar e publicar."""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/google/gemma-4-e4b"))

root_agent = Agent(
    model=MODEL,
    name="deploy_agent",
    description="Says hello.",
    instruction="Reply with a short friendly greeting.",
)
