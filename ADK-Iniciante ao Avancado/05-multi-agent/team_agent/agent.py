import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-4b"), temperature=0, extra_body={"reasoning_effort": "none"})


def saudar(nome: str = "amigo") -> str:
    """Cumprimenta o usuário pelo nome."""
    return f"Olá, {nome}!"


def registrar_pedido(produto: str, quantidade: int) -> str:
    """Registra um pedido com o produto e a quantidade."""
    return f"Pedido registrado: {quantidade} x {produto}."


def despedir() -> str:
    """Despede-se do usuário."""
    return "Tchau! Até a próxima."


# description é o que o root lê para decidir a quem delegar
saudacao_agent = Agent(
    model=MODEL,
    name="saudacao_agent",
    description="Cuida de cumprimentos e saudações.",
    instruction="Use saudar com o nome do usuário e responda com o resultado da tool.",
    tools=[saudar],
)

pedido_agent = Agent(
    model=MODEL,
    name="pedido_agent",
    description="Cuida de pedidos: quando o usuário quer comprar algo.",
    instruction="Use registrar_pedido com o produto e a quantidade da mensagem do usuário e responda com o resultado da tool.",
    tools=[registrar_pedido],
)

despedida_agent = Agent(
    model=MODEL,
    name="despedida_agent",
    description="Cuida de despedidas e adeus.",
    instruction="Use despedir e responda com o resultado da tool.",
    tools=[despedir],
)

root_agent = Agent(
    model=MODEL,
    name="coordenador",
    description="Coordenador que delega para os especialistas.",
    instruction="Delegue cumprimentos para saudacao_agent, pedidos para pedido_agent e despedidas para despedida_agent. Qualquer outra coisa, responda você mesmo.",
    sub_agents=[saudacao_agent, pedido_agent, despedida_agent],
)
