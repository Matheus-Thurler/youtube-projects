import os

from google.adk.agents import LlmAgent
from google.adk.models.lite_llm import LiteLlm

# {user:name?} é lido do state; "?" evita erro se a chave não existir
root_agent = LlmAgent(
    model=LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/google/gemma-4-e4b")),
    name="chat_agent",
    instruction="Você é um assistente. O nome do usuário é {user:name?}. Responda em uma frase.",
    output_key="last_reply",  # a resposta final fica em state["last_reply"]
)
