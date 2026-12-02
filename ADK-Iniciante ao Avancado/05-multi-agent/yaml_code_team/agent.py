"""Código Python chamando o YAML: o ADK acha este root_agent, que vem do arquivo de config."""
from pathlib import Path

from google.adk.agents import config_agent_utils

CONFIG = Path(__file__).parent / "root_agent.yaml"

root_agent = config_agent_utils.from_config(str(CONFIG))

