"""ParallelAgent: dois pesquisadores ao mesmo tempo; depois um sintetizador (SequentialAgent)."""
import os

from google.adk.agents import Agent, ParallelAgent, SequentialAgent
from google.adk.models.lite_llm import LiteLlm

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

energy = Agent(
    model=MODEL, name="energy_researcher",
    instruction="Resuma em 2 linhas as novidades em energia renovável.",
    output_key="energy_result",
)
ev = Agent(
    model=MODEL, name="ev_researcher",
    instruction="Resuma em 2 linhas as novidades em veículos elétricos.",
    output_key="ev_result",
)
synthesizer = Agent(
    model=MODEL, name="synthesizer",
    instruction="Combine os resultados em um parágrafo.\nEnergia: {energy_result}\nEVs: {ev_result}",
)

root_agent = SequentialAgent(
    name="research_pipeline",
    sub_agents=[ParallelAgent(name="parallel_research", sub_agents=[energy, ev]), synthesizer],
)
