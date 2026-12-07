"""Workflow (grafo, ADK 2.0): fluxo fixo em sequência. Substitui o SequentialAgent (deprecated)."""
import os

from google.adk import Agent, Workflow
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

pedido_agent = Agent(
    model=MODEL, name="pedido_agent",
    instruction="Extract the order from the user message. Reply ONLY like: '<quantity> x <product>'.",
)
confirmacao_agent = Agent(
    model=MODEL, name="confirmacao_agent",
    # a saída do nó anterior chega como entrada deste nó: sem output_key nem {pedido}
    instruction="Confirm to the user, in Portuguese, the order you received.",
)

# uma linha de edges = nós em ordem; cada saída vira a entrada do próximo
root_agent = Workflow(
    name="pedido_workflow",
    edges=[("START", pedido_agent, confirmacao_agent)],
)
