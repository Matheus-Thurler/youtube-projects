"""Time SRE de exemplo: especialistas em paralelo, depois um relatório.

As tools são falsas (dados fixos). O cenário SRE é exemplo do projeto, não da doc do ADK.
"""
import os

from google.adk import Agent, Workflow
from google.adk.models.lite_llm import LiteLlm
from google.adk.workflow import JoinNode

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})


def query_metrics(service: str) -> dict:
    """Returns latency and error metrics for a service."""
    return {"service": service, "p95_seconds": 4.8, "error_rate": 0.12}


def search_logs(service: str) -> dict:
    """Returns recent error logs for a service."""
    return {"service": service, "errors": ["HTTP 500 upstream timeout", "DB connection pool exhausted"]}


metrics_agent = Agent(
    model=MODEL, name="metrics_agent", tools=[query_metrics],
    instruction="Check the metrics of the service in the alert and summarize in 2 lines.",
)
logs_agent = Agent(
    model=MODEL, name="logs_agent", tools=[search_logs],
    instruction="Check the logs of the service in the alert and summarize in 2 lines.",
)
report_agent = Agent(
    model=MODEL, name="report_agent",
    # recebe o dict do JoinNode: {"metrics_agent": "...", "logs_agent": "..."}
    instruction="You receive findings keyed by agent name. Write a short incident report with probable cause and next step.",
)

join = JoinNode(name="join")

root_agent = Workflow(
    name="sre_team",
    edges=[
        ("START", metrics_agent, join),
        ("START", logs_agent, join),
        (join, report_agent),
    ],
)
