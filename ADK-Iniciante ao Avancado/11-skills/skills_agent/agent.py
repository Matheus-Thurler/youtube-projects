"""Skills: instruções e recursos que o agente carrega só quando precisa."""

import os

import pathlib

from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm
from google.adk.skills import load_skill_from_dir, models
from google.adk.tools import skill_toolset

MODEL = LiteLlm(model=os.getenv("LLM_MODEL", "lm_studio/qwen/qwen3.5-9b"), temperature=0, extra_body={"reasoning_effort": "none"})

# skill em arquivos
incident_skill = load_skill_from_dir(pathlib.Path(__file__).parent / "skills" / "incident-report")

# skill em código
greeting_skill = models.Skill(
    frontmatter=models.Frontmatter(name="greeting-skill", description="Greets a specific person in a friendly way."),
    instructions="Read the 'references/hello.txt' file and greet the user by name following it.",
    resources=models.Resources(references={"hello.txt": "Say: Olá, <name>! Bom ter você aqui."}),
)

root_agent = Agent(
    model=MODEL,
    name="skills_agent",
    instruction="You are a helpful assistant that uses skills to perform tasks. Answer in Portuguese.",
    tools=[skill_toolset.SkillToolset(skills=[incident_skill, greeting_skill])],
)
