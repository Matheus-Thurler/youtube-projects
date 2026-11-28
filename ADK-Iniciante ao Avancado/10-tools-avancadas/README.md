# 10 - Tools avançadas

Fonte: só a doc oficial do ADK. Continua o ep 02.
Docs: https://adk.dev/tools-custom/function-tools/ · https://adk.dev/tools-custom/confirmation/ · https://adk.dev/tools-custom/openapi-tools/ · https://adk.dev/tools-custom/authentication/

## 1. Long running function tools
- Para tarefas feitas **fora** do agente e demoradas. A tool só **inicia** e pode devolver um resultado inicial (ex.: id do ticket).
- O Runner pausa a execução. O cliente consulta o andamento e devolve um `FunctionResponse` intermediário ou final com o **mesmo id** da chamada.
- Aviso da doc: ela gerencia a tarefa, não deve executar o trabalho longo.
- Com [Resume](https://adk.dev/runtime/resume/), envie também o `invocation_id`.

## 2. Agent-as-a-Tool (`AgentTool`)
| | `AgentTool` | `sub_agents` (ep 05) |
|---|---|---|
| Quem responde o usuário | o agente pai, com o resultado | o sub-agente |
| Controle | continua no pai | transferido |

`skip_summarization=True` pula o resumo do pai sobre a resposta.

## 3. Confirmação humana
- `FunctionTool(func, require_confirmation=True)` ou uma função que decide pelos argumentos.
- Avançado: `tool_context.request_confirmation(hint=..., payload=...)`. Cheque `tool_context.tool_confirmation.confirmed` para tratar a recusa.
- Sem UI: responder via `/run_sse` com `FunctionResponse` de nome `adk_request_confirmation`.
- Limitação da doc: não funciona com `DatabaseSessionService` nem `VertexAiSessionService`.

## 4. OpenAPI
`OpenAPIToolset` lê uma spec OpenAPI 3.x e cria uma `RestApiTool` por operação. O nome vem do `operationId` e a descrição do `summary`.

## 5. Autenticação (sem exemplo: exige credencial real)
- Em `OpenAPIToolset`: parâmetros `auth_scheme` e `auth_credential`.
- Chave de API em query:

```python
from google.adk.tools.openapi_tool.auth.auth_helpers import token_to_scheme_credential

auth_scheme, auth_credential = token_to_scheme_credential("apikey", "query", "apikey", "YOUR_API_KEY")
```
- Tipos: `API_KEY`, `HTTP`, `OAUTH2`, `OPEN_ID_CONNECT`, `SERVICE_ACCOUNT`.
- A doc recomenda um gerenciador de autenticação ou de segredos em produção, `.env` fora do git em desenvolvimento, e alerta sobre guardar token no session state.

## Exemplo (uv)
Instalar: `uv sync`. Modelo local (LM Studio, como no ep 03): `lms server start` e copie o `.env`:

```shell
for a in long_running_agent agent_tool_agent confirmation_agent openapi_agent; do cp .env.example $a/.env; done
uv run adk web
```
| Agente | Teste |
|---|---|
| `long_running_agent` | *Quero reembolso de 500 para um curso* |
| `agent_tool_agent` | *Resuma: ...* (cole um texto) |
| `confirmation_agent` | *Reembolse 200* e depois *Reembolse 5000* (abre a confirmação) |
| `openapi_agent` | *Procure o pet Rex* (chama httpbin.org, precisa de internet) |

## Roteiro do vídeo
1. `LongRunningFunctionTool` e a pausa nos eventos.
2. `AgentTool` vs `sub_agents`.
3. Confirmação humana no `adk web`.
4. OpenAPI: spec vira tools. Fechar com autenticação.
