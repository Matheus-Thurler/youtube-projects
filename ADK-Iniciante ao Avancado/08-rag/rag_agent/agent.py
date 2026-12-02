import os
from pathlib import Path

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.tools.retrieval.files_retrieval import FilesRetrieval
from llama_index.embeddings.openai_like import OpenAILikeEmbedding

DOCS = Path(__file__).parent / "docs"

# Indexa os arquivos da pasta e expõe a tool search_documents(query)
runbooks = FilesRetrieval(
    name="search_documents",
    description="Busca nos runbooks da equipe.",
    input_dir=str(DOCS),
    # sem isso o padrão é o embedding do Gemini
    embedding_model=OpenAILikeEmbedding(
        model_name=os.getenv("EMBEDDING_MODEL", "text-embedding-nomic-embed-text-v1.5"),
        api_base=os.getenv("LM_STUDIO_API_BASE", "http://localhost:1234/v1"),
        api_key=os.getenv("LM_STUDIO_API_KEY", "lm-studio"),
    ),
)

root_agent = Agent(
    model=LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"}),
    name="rag_agent",
    instruction="Responda usando a tool de busca nos runbooks. Se não achar, diga que não sabe.",
    tools=[runbooks],
)
