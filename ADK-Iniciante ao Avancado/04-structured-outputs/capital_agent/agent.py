import os

from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm
from pydantic import BaseModel, Field


class CapitalOutput(BaseModel):
    capital: str = Field(description="The capital of the country.")


root_agent = LlmAgent(
    model=LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"}),
    name="capital_agent",
    description="Returns the capital of a country as JSON.",
    instruction='You are a Capital Information Agent. Given a country, respond ONLY with a JSON object containing the capital. Format: {"capital": "capital_name"}',
    output_schema=CapitalOutput,
    output_key="found_capital",  # resultado fica em state["found_capital"]
)
