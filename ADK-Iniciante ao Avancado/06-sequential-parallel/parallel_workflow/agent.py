"""Workflow (grafo, ADK 2.0): fan-out + JoinNode. Substitui o ParallelAgent (deprecated)."""
import os

from google.adk import Agent, Workflow
from google.adk.models.lite_llm import LiteLlm
from google.adk.workflow import JoinNode

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

energy = Agent(
    model=MODEL, name="energy_researcher",
    instruction="Resuma em 2 linhas as novidades em energia renovável.",
)
ev = Agent(
    model=MODEL, name="ev_researcher",
    instruction="Resuma em 2 linhas as novidades em veículos elétricos.",
)
synthesizer = Agent(
    model=MODEL, name="synthesizer",
    # recebe o dict do JoinNode: {"energy_researcher": "...", "ev_researcher": "..."}
    instruction="Você recebe os resultados de dois pesquisadores, chaveados pelo nome. Responda só com um parágrafo que combine os dois.",
)

join = JoinNode(name="join")  # espera todos os ramos e entrega {nome_do_nó: saída}

# 'START' em mais de uma linha = ramos em paralelo; o JoinNode é a barreira
root_agent = Workflow(
    name="research_workflow",
    edges=[
        ("START", energy, join),
        ("START", ev, join),
        (join, synthesizer),
    ],
)
