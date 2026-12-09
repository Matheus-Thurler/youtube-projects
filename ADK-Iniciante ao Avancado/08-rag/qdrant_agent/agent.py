"""RAG com Qdrant local (Docker) via MCP: tools qdrant-store e qdrant-find."""
import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StdioConnectionParams
from mcp import StdioServerParameters

qdrant = McpToolset(
    connection_params=StdioConnectionParams(
        server_params=StdioServerParameters(
            command="uvx",
            args=["mcp-server-qdrant"],
            env={
                "QDRANT_URL": os.getenv("QDRANT_URL", "http://localhost:6340"),
                "COLLECTION_NAME": os.getenv("COLLECTION_NAME", "runbooks"),
                "PATH": os.environ["PATH"],  # o uvx precisa achar o uv
            },
        ),
        timeout=120,  # a 1ª execução baixa o modelo de embedding
    ),
)

root_agent = Agent(
    model=LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"}),
    name="qdrant_agent",
    instruction=(
        "Você guarda e busca runbooks. Para guardar, use qdrant-store. "
        "Para responder perguntas, chame qdrant-find UMA única vez e responda só com o que ele devolver. "
        "Se nada do resultado responder à pergunta, diga que não sabe."
    ),
    tools=[qdrant],
)
