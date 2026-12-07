# 06 - Workflows: Sequential e Parallel

Fontes (só doc oficial): https://adk.dev/graphs/ · https://adk.dev/graphs/routes/ · https://adk.dev/agents/workflow-agents/

No ep 05 quem decide o próximo agente é o LLM. Aqui o fluxo é fixo: execução determinística, **sem consultar um modelo** para decidir a ordem.

> **`SequentialAgent` e `ParallelAgent` estão deprecated** (Python, TypeScript, Go, Kotlin). Criar um deles emite `DeprecationWarning: ... deprecated in favor of Workflow and will be removed in a future version`. A doc manda usar **`Workflow`** (graph-based, ADK 2.0). Por isso a aula **ensina só `Workflow`**; os agentes antigos aparecem apenas na tabela de/para (você vai vê-los em código legado).

## Como o `Workflow` funciona (conceito)
- Você declara **nós** (agentes, funções, tools) e **arestas** (`edges`): quem roda depois de quem.
- Cada nó devolve um valor; esse valor é a **entrada do próximo nó**. Não precisa de `output_key` nem de `{chave}` no prompt.
- Um nó agente recebe a entrada como mensagem do usuário.
- `"START"` é o ponto de entrada.

## Sequencial = uma linha de `edges`
`sequential_workflow/agent.py`
```python
root_agent = Workflow(
    name="pedido_workflow",
    edges=[("START", pedido_agent, confirmacao_agent)],
)
```
`START` → `pedido_agent` → `confirmacao_agent`, nessa ordem. A saída do pedido (`2 x Pizza`) vira a entrada da confirmação.

## Paralelo = `"START"` em várias linhas + `JoinNode`
`parallel_workflow/agent.py`
```python
join = JoinNode(name="join")
root_agent = Workflow(
    name="research_workflow",
    edges=[
        ("START", energy, join),   # ramo 1
        ("START", ev, join),       # ramo 2
        (join, synthesizer),       # depois que os dois terminam
    ],
)
```
- Listar `"START"` em mais de uma linha cria **ramos paralelos** (fan-out).
- O `JoinNode` é a **barreira** (fan-in): espera todos os ramos e entrega ao próximo nó um **dict `{nome_do_nó: saída}`**, ex.: `{"energy_researcher": "...", "ev_researcher": "..."}`.
- Os eventos dos ramos chegam intercalados: a ordem entre eles **não é garantida** (o `JoinNode` garante só que o `synthesizer` roda depois dos dois).

## De/para (template deprecated → Workflow)
| Padrão | Antigo (deprecated) | Novo (`Workflow`) |
|---|---|---|
| Sequência | `SequentialAgent(sub_agents=[a, b])` | `edges=[("START", a, b)]` |
| Paralelo | `ParallelAgent(sub_agents=[a, b])` | `("START", a, join)`, `("START", b, join)` |
| Juntar resultados | `output_key` + `{chave}` no prompt | `JoinNode` entrega o dict ao próximo nó |
| Passar dado | `state` via `output_key` | saída do nó = entrada do próximo |
| Loop / condição | `LoopAgent` | rotas e ciclos no grafo (ep 12), código (ep 13) |

Limite da doc: um `Workflow` **ainda não pode ser sub-agente de um `LlmAgent`**. Ele é o agente raiz.

## Como os template agents funcionavam (referência)
Docs: https://adk.dev/agents/workflow-agents/sequential-agents/ e `.../parallel-agents/`.
- `SequentialAgent`: roda `sub_agents` na ordem com o **mesmo `InvocationContext`**; dado passa por `output_key` (grava em `state`) e `{chave}` no prompt.
- `ParallelAgent`: inicia todos os `sub_agents` juntos, cada um em **branch própria** (sem histórico compartilhado, mas **state compartilhado**). Não junta resultados: emite eventos conforme chegam; leia o `output_key` num agente posterior.

## Exemplo (uv)
Instalar: `uv sync`. Modelo local (LM Studio, como no ep 03): `lms server start` e copie o `.env`:

```shell
for a in sequential_workflow parallel_workflow; do cp .env.example $a/.env; done
uv run adk web
```
- `sequential_workflow`: *Quero 2 pizzas de calabresa*. Veja os nós `pedido_agent` e `confirmacao_agent` no grafo.
- `parallel_workflow`: qualquer mensagem. Dois pesquisadores rodam juntos, `join` espera, `synthesizer` combina.

## Roteiro do vídeo
1. Delegação por LLM (ep 05) vs fluxo fixo.
2. Mostrar o `DeprecationWarning` e o aviso da doc: usar `Workflow`.
3. `Workflow` sequencial: uma linha de `edges`, saída vira entrada.
4. `Workflow` paralelo: fan-out, `JoinNode`, dict por nome; ordem dos eventos não é garantida.
5. Tabela de/para com o legado e ponte para o ep 12 (`LoopAgent` e rotas) e ep 13 (workflows dinâmicos).
