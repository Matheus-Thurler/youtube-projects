# 12-workflow-agents

Fonte: só a doc oficial do ADK.
Docs: https://adk.dev/agents/workflow-agents/ · https://adk.dev/graphs/ · https://adk.dev/graphs/routes/

> **Aviso da doc:** em ADK Python, TypeScript, Go e Kotlin, os *template workflows* (Sequential, Parallel, Loop) estão marcados como **deprecated**: foram superados pelos **workflows baseados em grafo** e pelos **workflows dinâmicos**. A doc ainda lista os três estilos como complementares (grafo, dinâmico, agentes prontos). Vale mostrar os dois no vídeo, deixando claro isso.

## Parte A. LoopAgent (template workflow)
Grafo sequencial/paralelo (`Workflow`, `JoinNode`) está no ep 06. Workflows dinâmicos, humano no loop e retry no ep 13.

### LoopAgent
Doc: https://adk.dev/agents/workflow-agents/loop-agents/
- Repete os sub-agentes até `max_iterations` ou até um sub-agente sinalizar `escalate`. Em Python, `max_iterations` é `None` por padrão: sem `escalate`, o loop não para.
- `escalate`: evento com `actions=EventActions(escalate=True)`, ou `callback_context.actions.escalate = True` / `tool_context.actions.escalate = True`.
- Exemplo da doc: Writer + Critic com tool `exit_loop`, no máximo 5 iterações.

## Parte B. Workflows baseados em grafo (ADK 2.0)
Doc: https://adk.dev/graphs/ · rotas: https://adk.dev/graphs/routes/

- O processo vira um grafo de **nós** (agente, tool, função sua, entrada humana, outro `Workflow`) e **arestas** (`edges`). Combina raciocínio de IA com código determinístico.
- Vantagens segundo a doc: lógica precisa de transição, ramificação e estado, cadeias de funções sem IA, mais previsibilidade que prompts longos.
- Grafo sequencial e fan-out + `JoinNode` já foram vistos no ep 06. Aqui: rotas, loop e aninhamento.
- **Rotas condicionais:** uma função devolve `Event(route=...)` e a aresta mapeia cada valor ao nó:

```python
def router(node_input: str):
    return Event(route=[r.strip() for r in node_input.split(",")])

Workflow(name="routing_workflow", edges=[
    ("START", process_message, router),
    (router, {"BUG": response_1_bug, "CUSTOMER_SUPPORT": response_2_support,
              "LOGISTICS": response_3_logistics}),
])
```
  Valores de rota podem ser string, número ou booleano; `DEFAULT_ROUTE` pega o que não casou; lista de rotas dispara todas as ramificações.
- **Workflows aninhados:** um `Workflow` é um nó; no máximo um nó terminal com saída (senão `ValueError`; una os ramos com `JoinNode`).
- **Loop no grafo:** uma aresta de volta (back-edge) a um nó anterior; todo ciclo precisa de ao menos uma aresta condicional.
- Agente como nó roda em modo `single_turn` por padrão; modo `chat` só logo após `START`.
- Limitação: algumas integrações de terceiros podem não funcionar com grafos.
- Outras páginas: https://adk.dev/graphs/data-handling/ · https://adk.dev/graphs/dynamic/ · https://adk.dev/graphs/human-input/ · https://adk.dev/graphs/retry/

## Exemplo (uv)
Pasta criada com `uv init` + `uv add google-adk`. Instalar: `uv sync`.

`graph_agent` não usa LLM, então não precisa de `.env`.

```shell
uv run adk web   # escolha graph_agent
```
`graph_agent` usa só funções: *deu erro no checkout* vai para a rota BUG.

## Sugestão de roteiro do vídeo
1. `LoopAgent`: exemplo da doc e o aviso de deprecação.
2. Recap do grafo do ep 06 e rota condicional (`Event(route=...)`, `DEFAULT_ROUTE`).
3. Loop por back-edge e `Workflow` aninhado.
