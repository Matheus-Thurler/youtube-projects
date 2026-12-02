"""Confirmação humana: acima de 1000 a tool pausa e pede aprovação."""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import FunctionTool

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})


def reimburse(amount: int) -> dict:
    """Reimburses an amount to the employee."""
    return {"status": "ok", "amount": amount}


def needs_confirmation(amount: int) -> bool:
    return amount > 1000


root_agent = Agent(
    model=MODEL,
    name="confirmation_agent",
    instruction="Use reimburse to pay reimbursements.",
    tools=[FunctionTool(reimburse, require_confirmation=needs_confirmation)],
)
