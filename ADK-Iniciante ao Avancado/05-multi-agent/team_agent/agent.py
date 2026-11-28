import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/google/gemma-4-e4b"))


def say_hello(name: str = "there") -> str:
    """Provides a simple greeting."""
    return f"Hello, {name}!"


def say_goodbye() -> str:
    """Provides a simple farewell."""
    return "Goodbye! Have a great day."


# description é o que o root lê para decidir a quem delegar
greeting_agent = Agent(
    model=MODEL,
    name="greeting_agent",
    description="Handles simple greetings and hellos using the say_hello tool.",
    instruction="You only greet the user. Use say_hello.",
    tools=[say_hello],
)

farewell_agent = Agent(
    model=MODEL,
    name="farewell_agent",
    description="Handles simple farewells and goodbyes using the say_goodbye tool.",
    instruction="You only say goodbye. Use say_goodbye.",
    tools=[say_goodbye],
)

# Fluxo de dados: output_key grava a resposta em state["pedido"];
# {pedido?} na instruction de outro agente lê esse valor (o "?" evita erro se ainda não existe).
pedido_agent = Agent(
    model=MODEL,
    name="pedido_agent",
    description="Extracts the product and quantity from an order message the user wants to place.",
    instruction="Extract the order from the user message. Reply ONLY like: '<quantity> x <product>'.",
    output_key="pedido",  # resultado fica em state["pedido"]
)

confirmacao_agent = Agent(
    model=MODEL,
    name="confirmacao_agent",
    description="Confirms the order already saved, when the user asks to confirm or finish it.",
    instruction="Confirm to the user the saved order: {pedido?}. If empty, say there is no order yet.",
)

root_agent = Agent(
    model=MODEL,
    name="coordinator",
    description="Coordinator that delegates greetings and farewells to specialists.",
    instruction=(
        "Delegate greetings to greeting_agent and farewells to farewell_agent. "
        "Delegate new orders to pedido_agent and order confirmations to confirmacao_agent. "
        "Answer anything else yourself."
    ),
    sub_agents=[greeting_agent, farewell_agent, pedido_agent, confirmacao_agent],
)
