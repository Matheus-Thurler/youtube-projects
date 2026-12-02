import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm


def get_status(service: str) -> dict:
    """Returns the status of a service."""
    return {"status": "success", "service": service, "state": "ok"}


root_agent = Agent(
    model=LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"}),
    name="obs_agent",
    instruction="Use get_status para responder sobre serviços.",
    tools=[get_status],
)
