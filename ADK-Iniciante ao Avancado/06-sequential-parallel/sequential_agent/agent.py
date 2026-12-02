"""SequentialAgent: roda os sub-agentes na ordem da lista, sem LLM decidindo o fluxo."""
import os

from google.adk.agents import Agent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

pedido_agent = Agent(
    model=MODEL, name="pedido_agent",
    instruction="Extract the order from the user message. Reply ONLY like: '<quantity> x <product>'.",
    output_key="pedido",  # grava em state["pedido"]
)
confirmacao_agent = Agent(
    model=MODEL, name="confirmacao_agent",
    instruction="Confirm to the user, in Portuguese, this order: {pedido}",  # lê o state
)

root_agent = SequentialAgent(name="pedido_pipeline", sub_agents=[pedido_agent, confirmacao_agent])
