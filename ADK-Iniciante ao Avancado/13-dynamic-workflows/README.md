# 13 - Workflows dinâmicos, humano no loop e retry

Fonte: só a doc oficial do ADK (ADK 2.0+). Continua o ep 12.
Docs: https://adk.dev/graphs/dynamic/ · https://adk.dev/graphs/human-input/ · https://adk.dev/graphs/retry/

## 1. Workflow dinâmico
- Use quando o grafo estático ficar complicado (loops, ramificações): a ordem é escrita em Python.
- `@node` transforma função em nó. O orquestrador chama `await ctx.run_node(...)` e recebe a saída direto, sem usar state.
- Orquestrador exige `@node(rerun_on_resume=True)`: ao retomar, o corpo roda de novo e nós já concluídos são pulados.
- Paralelo: `asyncio.gather` com `use_sub_branch=True`.

## 2. Humano no loop
- Um nó faz `yield RequestInput(message=...)` e o workflow pausa. A resposta vira a entrada do próximo nó.
- Opções: `message`, `payload`, `response_schema` (a resposta já precisa vir no formato).
- Não precisa de modelo. Para aprovar chamada de tool de um `LlmAgent`, veja a confirmação no ep 10.

## 3. Retry e timeout
| Opção de `RetryConfig` | Padrão |
|---|---|
| `max_attempts` (conta a original) | 5 |
| `initial_delay` | 1 s |
| `max_delay` | 60 s |
| `backoff_factor` | 2.0 |
| `jitter` | 1.0 |
| `exceptions` | todos os erros |

- Repita só erro transitório, e deixe o trabalho seguro para repetir (efeito colateral pode acontecer duas vezes).
- `timeout` vale por tentativa e gera `NodeTimeoutError`.
- A contagem de tentativas não é salva: após pausa ou reinício volta a 1.

## Exemplo (uv)
Instalar: `uv sync`. Sem LLM, então não precisa de `.env`.

```shell
uv run adk web
```
| Agente | Teste |
|---|---|
| `dynamic_workflow` | *oi mundo* |
| `hitl_workflow` | mande qualquer coisa, responda o nome do serviço |
| `retry_workflow` | mande qualquer coisa e veja as 3 tentativas |

## Roteiro do vídeo
1. Grafo (ep 12) vs dinâmico.
2. Loop e paralelo em Python.
3. Pausa com `RequestInput`.
4. Retry e timeout, com os cuidados.
