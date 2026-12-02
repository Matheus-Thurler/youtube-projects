# 05 - Multi-agent

Fonte: só a doc oficial do ADK: [Agent team (tutorial)](https://adk.dev/tutorials/agent-team/), [Collaborative agent teams](https://adk.dev/workflows/collaboration/), [LlmAgent](https://adk.dev/agents/llm-agents/), [Overview](https://adk.dev/get-started/about/).

## Por que um time de agentes (doc, tutorial Step 3)
Em vez de um agente único com tools e instruções cada vez maiores:
1. Vários agentes **especializados**.
2. Um **root agent** (orquestrador) que recebe o pedido.
3. O root **delega** ao sub-agente certo conforme a intenção do usuário.

Vantagens citadas: modularidade, especialização (instruções e modelo por tarefa), escalabilidade e eficiência (modelos mais simples/baratos para tarefas simples).

## Como o root escolhe (doc)
- `name` é usado internamente para um agente referenciar/delegar a outro.
- `description` é usada principalmente por *outros* agentes LLM para decidir se devem rotear a tarefa. A doc pede que seja específica o bastante para diferenciar dos pares ("Handles inquiries about current billing statements", não só "Billing agent").

## Time com modos (doc, ADK Python 2.0 / Go 2.0)
```python
from google.adk import Agent

weather_agent = Agent(
    name="weather_checker",
    mode="single_turn",         # no user interaction
    tools=[get_weather, user_info, geocode_address],
)
flight_agent = Agent(
    name="flight_booker",
    mode="task",                # can ask user questions
    input_schema=FlightInput,
    output_schema=FlightResult,
    tools=[search_flights, book_flight],
)
root = Agent(
    name="travel_planner",      # coordinator agent
    sub_agents=[weather_agent, flight_agent],
    # Auto-injects delegation tools named after each subagent
)
```

| | `chat` (default) | `task` | `single_turn` |
|---|---|---|---|
| Interação com usuário | Livre | Só para esclarecimento | Nenhuma |
| Controle | Até handoff manual | Até a tarefa terminar | Retorna após a tarefa |
| Execução paralela | Não | Não | Sim |
| Retorno ao pai | Manual (`transfer`) | Automático (`finish_task`) | Automático (com resultado) |

Regras da doc:
- `mode` é só para sub-agentes; **não** configure o root com `mode`.
- Agentes `task` e `single_turn` rodam em branch de sessão isolado; em paralelo não enxergam os eventos dos pares.
- Agentes `task` devem ser folhas (sem sub-agentes).
- Modo `task` está desativado em workflows baseados em grafo no ADK Python 2.0.0.

## Agente como tool (doc)
`AgentTool` embrulha outro agente para delegação. A doc do `LlmAgent` diz que, em Python, é preferível `mode='single_turn'` + `sub_agents`, evitando `AgentTool(agent=...)` direto.

## Configuração de transferência e regras globais (doc)
`disallow_transfer_to_parent`, `disallow_transfer_to_peers`; regras comuns a todos os agentes com `GlobalInstructionPlugin`: https://adk.dev/workflows/collaboration/

## Exemplo (uv)
Pasta criada com `uv init` + `uv add google-adk`. Instalar: `uv sync`. Modelo local (LM Studio, como no ep 03): `lms server start` e `cp .env.example team_agent/.env`. Troque o modelo em `LLM_MODEL`.

```shell
uv run adk web
```
Escolha `team_agent`. Diga *Hi!*, *quero 2 pizzas* e *tchau* e veja, nos eventos, o `coordenador` delegando a cada sub-agente. `team_agent/agent.py`: root + três especialistas (`saudacao_agent`, `pedido_agent`, `despedida_agent`), cada um com `description` clara e **uma tool própria** (`saudar`, `registrar_pedido`, `despedir`).

## Mesmo time em YAML (Agent Config)
Doc: https://adk.dev/agents/config/ (recurso experimental).

`yaml_team/` é o `team_agent` sem montar agente em Python:

```
yaml_team/
├── __init__.py
├── .env
├── root_agent.yaml        # coordenador
├── agents/                # um YAML por sub-agente
│   ├── saudacao_agent.yaml
│   ├── pedido_agent.yaml
│   └── despedida_agent.yaml
├── tools.py               # funções usadas como tools
└── models.py              # LiteLlm (modelo local)
```

- O root liga os sub-agentes por `sub_agents: - config_path: agents/x.yaml` (caminho relativo, dentro da pasta do agente).
- Tools entram pelo nome completo: `yaml_team.tools.saudar`.
- O YAML não passa argumentos de construtor, então o `LiteLlm` fica em `models.py` e é referenciado com `model_code`.

Rodar: `cp .env.example yaml_team/.env`, `uv run adk web` e escolher `yaml_team`.

### Duas formas de carregar o YAML
| Pasta | O que tem | Quem lê o YAML |
|---|---|---|
| `yaml_team/` | só config (`root_agent.yaml`) | o ADK, direto |
| `yaml_code_team/` | os mesmos YAMLs + `agent.py` | o seu código, com `config_agent_utils.from_config()` |

O ADK procura `root_agent` nesta ordem: `__init__.py`, `agent.py`, `root_agent.yaml`.

Cada pasta é independente, com seus próprios YAMLs. A diferença é o `agent.py`, e os nomes completos nos YAMLs (`yaml_team.*` vs `yaml_code_team.*`). Use a forma com código quando precisar fazer algo em Python antes ou depois de carregar o agente.

Para rodar: `cp .env.example yaml_code_team/.env`, `uv run adk web` e escolher `yaml_code_team`.

## Por que cada especialista tem uma tool
Modelo local pequeno delega bem quando cada sub-agente tem **uma tool própria**: a `description` diz *quando* chamar o agente, a tool diz *o que* ele faz. O pedido (`produto`, `quantidade`) já sai como argumento da tool, sem schema extra. Sem tool, o sub-agente pode chamar `transfer_to_agent` para si mesmo e o ADK dá `cannot transfer to itself`.

Fica de fora de propósito (outras aulas): passar valor entre agentes com `output_key` e `{chave?}` (ep 07, state), saída estruturada com `output_schema` (ep 04) e ordem fixa (ep 06 e ep 12).

## Por que Qwen neste ep
Com o `gemma-4-e4b`, o agente chamava a tool e depois o modelo só "pensava" e não respondia: `MODEL_RETURNED_NO_CONTENT`. Mudanças no `LiteLlm`:
- `temperature=0`: o modelo escolhe sempre a palavra mais provável, sem sorteio. Respostas mais previsíveis.
- `extra_body={"reasoning_effort": "none"}`: pede ao LM Studio para não gerar *thought*. Tela limpa e mais rápido. No `gemma-4-e4b` isso quebra (resposta vazia depois da tool); no Qwen funciona.
- Modelo `qwen/qwen3.5-4b` (3 GB): `lms get qwen/qwen3.5-4b`. O `qwen/qwen3.5-9b` (6 GB) também passou no teste. Só esta aula usa o 4b como padrão.

Teste de delegação (6 mensagens em PT e EN: saudação, pedido, despedida; 3 rodadas): `qwen3.5-9b` 18/18, `qwen3.5-4b` 18/18, `gemma-4-e4b` 6/18 com `reasoning_effort="none"`. O mesmo código no gemma, **sem** o `extra_body`, dá 18/18 (com *thought* na tela). O `yaml_team` e o `yaml_code_team` também deram 18/18 no 4b.

## Roteiro do vídeo
1. Limite do agente único e por que dividir.
2. Criar 3 sub-agentes com `name`, `description` clara e uma tool.
3. Root com `sub_agents=[...]` e ver a delegação no `adk web` (eventos).
4. Modos `chat`, `task`, `single_turn` (tabela).
5. O mesmo time em YAML.
6. Por que Qwen: erro `MODEL_RETURNED_NO_CONTENT`, `temperature=0` e `reasoning_effort="none"`.
7. Ligação com os episódios 07 (state), 06 (sequential e parallel) e 12 (workflow de grafo).
