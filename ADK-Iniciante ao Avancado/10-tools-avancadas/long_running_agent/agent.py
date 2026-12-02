"""LongRunningFunctionTool: a tool inicia a tarefa e o cliente devolve o resultado depois."""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools import LongRunningFunctionTool

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})


def ask_for_approval(purpose: str, amount: float) -> dict:
    """Ask the manager to approve a reimbursement."""
    # só inicia a tarefa; quem executa o trabalho longo é outro sistema
    return {"status": "pending", "purpose": purpose, "amount": amount, "ticket_id": "ticket-1"}


root_agent = Agent(
    model=MODEL,
    name="long_running_agent",
    instruction="Use ask_for_approval for any reimbursement. While status is pending, say you are waiting for approval.",
    tools=[LongRunningFunctionTool(func=ask_for_approval)],
)
