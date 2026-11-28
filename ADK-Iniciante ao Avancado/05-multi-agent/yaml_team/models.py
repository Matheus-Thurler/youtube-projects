import os

from google.adk.models.lite_llm import LiteLlm

# O YAML só referencia objetos pelo nome (não passa argumentos), então o modelo é montado aqui.
local_model = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/google/gemma-4-e4b"))
