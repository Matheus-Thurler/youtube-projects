# 11 - Skills

Fonte: só a doc oficial do ADK: https://adk.dev/skills/ · especificação: https://agentskills.io/specification

## O que é
Unidade de funcionalidade autocontida (instruções, recursos e tools) que o agente carrega **sob demanda**, para ocupar menos contexto.

| Nível | Conteúdo | Quando carrega |
|---|---|---|
| L1 metadados | `name` e `description` do frontmatter | descoberta |
| L2 instruções | corpo do `SKILL.md` | quando a skill é acionada |
| L3 recursos | `references/`, `assets/`, `scripts/` | quando preciso |

## Regras de validação
- `name`: até 64 caracteres, kebab-case. A pasta precisa ter o **mesmo nome**.
- `description`: obrigatória, até 1024 caracteres.
- Só o `SKILL.md` é obrigatório.

## Duas fontes
- Arquivos: `load_skill_from_dir(...)`. A pasta `skills/` fica ao lado do `agent.py`.
- Código: `models.Skill(frontmatter=..., instructions=..., resources=...)`.

As duas entram em `SkillToolset(skills=[...], additional_tools=[...])`. O toolset dá ao agente tools como `load_skill`, `load_skill_resource` e `run_skill_script`.

## Exemplo (uv)
Instalar: `uv sync`. Modelo local (LM Studio, como no ep 03): `lms server start` e `cp .env.example skills_agent/.env`.

```shell
uv run adk web
```
- *O checkout está fora do ar, clientes não conseguem pagar* (skill de arquivos).
- *Cumprimente a Ana* (skill em código).

Veja nos eventos o `load_skill` e o `load_skill_resource`.

## Roteiro do vídeo
1. Problema: instrução gigante gasta contexto.
2. Os três níveis e a estrutura de pastas.
3. Skill em arquivo, depois em código.
4. Mostrar o carregamento sob demanda nos eventos.
