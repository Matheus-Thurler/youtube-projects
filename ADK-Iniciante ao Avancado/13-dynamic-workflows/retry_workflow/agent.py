"""Retry e timeout por nó."""

from google.adk import Context, Event, Workflow
from google.adk.workflow import NodeTimeoutError, RetryConfig, node


class ServiceUnavailableError(Exception):
    """Falha transitória de um serviço remoto."""


@node(
    retry_config=RetryConfig(max_attempts=3, initial_delay=1.0, exceptions=[ServiceUnavailableError, NodeTimeoutError]),
    timeout=10.0,  # segundos por tentativa
)
async def fetch_forecast(ctx: Context):
    yield Event(message=f"Buscando previsão, tentativa {ctx.attempt_count}")
    if ctx.attempt_count < 3:  # falha de propósito: demo previsível
        raise ServiceUnavailableError("serviço fora")
    yield "sol"


def report(node_input: str):
    return Event(message=f"Previsão: {node_input}.")


root_agent = Workflow(name="retry_workflow", edges=[("START", fetch_forecast, report)])
