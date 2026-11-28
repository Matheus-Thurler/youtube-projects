# 06 - Workflows: Sequential e Parallel

Fonte: só a doc oficial do ADK: https://adk.dev/agents/workflow-agents/

No ep 05 quem decide o próximo agente é o LLM. Aqui o fluxo é fixo: execução determinística, **sem consultar um modelo** para decidir a ordem.

> **Aviso da doc:** em ADK Python, TypeScript, Go e Kotlin, os *template workflows* (Sequential, Parallel, Loop) estão marcados como **deprecated**: foram superados pelos **workflows baseados em grafo** e pelos **workflows dinâmicos**. A doc ainda lista os três estilos como complementares (grafo, dinâmico, agentes prontos). Vale mostrar os dois no vídeo, deixando claro isso.

| | `LlmAgent` + `sub_agents` | `SequentialAgent` | `ParallelAgent` |
|---|---|---|---|
| Quem decide | LLM | ordem da lista | todos ao mesmo tempo |
| Quantos rodam | os delegados | todos | todos |
| Uso | roteamento | pipeline | tarefas independentes |

### SequentialAgent
Doc: https://adk.dev/agents/workflow-agents/sequential-agents/
- Executa os sub-agentes na ordem da lista, passando o **mesmo `InvocationContext`** (mesmo state, inclusive `temp:`).
- A saída de cada um passa ao próximo gravando no state via `output_key`, lida na instrução com `{chave}`.
- Exemplo da doc: Code Writer → Code Reviewer → Code Refactorer.

### ParallelAgent
Doc: https://adk.dev/agents/workflow-agents/parallel-agents/
- Inicia o `run_async()` de todos os sub-agentes ao mesmo tempo.
- Cada um roda em **branch própria**: não há compartilhamento automático do histórico da conversa; mas o **session state é compartilhado** (o que um grava via `output_key` é visível para os outros e para agentes posteriores).
- O `ParallelAgent` não junta os resultados numa lista; ele emite os eventos conforme chegam (ordem não determinística). Para usar o resultado, leia do state (`output_key`).
- A doc recomenda não depender de uma branch ler uma chave que outra ainda está escrevendo.
- Exemplo da doc: três pesquisadores (energia renovável, veículos elétricos, captura de carbono).

## Exemplo (uv)
Instalar: `uv sync`. Modelo local (LM Studio, como no ep 03): `lms server start` e copie o `.env`:

```shell
cp .env.example sequential_agent/.env
cp .env.example parallel_agent/.env
uv run adk web
```
- `sequential_agent`: diga *Quero 2 pizzas de calabresa*. `pedido_agent` grava `state["pedido"]`, `confirmacao_agent` lê com `{pedido}`.
- `parallel_agent`: mande qualquer mensagem. Dois pesquisadores rodam juntos e o `synthesizer` combina `{energy_result}` e `{ev_result}`.

## Roteiro do vídeo
1. Delegação por LLM (ep 05) vs fluxo fixo (tabela).
2. `SequentialAgent` + `output_key` no `adk web` (eventos e aba State).
3. `ParallelAgent` + sintetizador: ordem dos eventos não é garantida.
4. Aviso de deprecação e ponte para o ep 12 (`LoopAgent` e grafo).
