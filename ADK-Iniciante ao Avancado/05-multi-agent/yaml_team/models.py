import os

from google.adk.models.lite_llm import LiteLlm

# O YAML só referencia objetos pelo nome (não passa argumentos), então o modelo é montado aqui.
local_model = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-4b"), temperature=0, extra_body={"reasoning_effort": "none"})
