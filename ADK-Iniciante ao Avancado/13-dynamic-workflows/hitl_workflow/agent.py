"""Humano no loop: o workflow pausa até o usuário responder."""

from google.adk import Workflow
from google.adk.events import RequestInput


def ask_service(node_input):
    yield RequestInput(message="Qual serviço devo reiniciar?")


def restart(node_input) -> str:
    return f"Reinício (simulado) de: {node_input}"


root_agent = Workflow(name="hitl_workflow", edges=[("START", ask_service, restart)])
