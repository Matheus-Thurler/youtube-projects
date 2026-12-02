"""OpenAPIToolset: gera tools a partir de uma spec OpenAPI."""

import os

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.openapi_tool.openapi_spec_parser.openapi_toolset import OpenAPIToolset

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

# httpbin.org só devolve o que recebeu: serve de API falsa. Não envie dado real.
SPEC = {
    "openapi": "3.0.0",
    "info": {"title": "Pet API", "version": "1.0.0"},
    "servers": [{"url": "https://httpbin.org"}],
    "paths": {
        "/get": {
            "get": {
                "operationId": "get_pet",
                "summary": "Gets a pet by name.",
                "parameters": [{"name": "name", "in": "query", "required": True, "schema": {"type": "string"}}],
                "responses": {"200": {"description": "OK"}},
            }
        }
    },
}

root_agent = Agent(
    model=MODEL,
    name="openapi_agent",
    instruction="Use get_pet to look up pets. Tell the user what the API returned.",
    tools=[OpenAPIToolset(spec_dict=SPEC)],  # uma tool por operação da spec
)
