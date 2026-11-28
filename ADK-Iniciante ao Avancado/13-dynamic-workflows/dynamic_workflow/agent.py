"""Workflow dinâmico: loop e paralelo em Python puro, sem LLM."""

import asyncio

from google.adk import Context, Workflow
from google.adk.workflow import node


@node
def improve(node_input: str) -> str:
    return node_input + "!"


@node
def shout(node_input: str) -> str:
    return node_input.upper()


@node(rerun_on_resume=True)  # obrigatório em quem chama ctx.run_node
async def orchestrator(ctx: Context, node_input) -> str:
    text = node_input.parts[0].text
    while text.count("!") < 3:  # loop comum no lugar de aresta de volta
        text = await ctx.run_node(improve, text)
    words = text.split()
    results = await asyncio.gather(*(ctx.run_node(shout, w, use_sub_branch=True) for w in words))
    return " ".join(results)


root_agent = Workflow(name="dynamic_workflow", edges=[("START", orchestrator)])
