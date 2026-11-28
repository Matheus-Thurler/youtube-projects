# 23 - Deploy

Fonte: só a doc oficial do ADK: https://adk.dev/deploy/ · [Cloud Run](https://adk.dev/deploy/cloud-run/) · [GKE](https://adk.dev/deploy/gke/) · [Agent Runtime](https://adk.dev/deploy/agent-runtime/)

## Opções (doc)
| Destino | Quando |
|---|---|
| Agent Runtime | serviço totalmente gerenciado para agentes (pago) |
| Cloud Run | contêiner com autoescala |
| GKE | mais controle, e para rodar modelos abertos |
| Outro contêiner (Docker, Podman) | rodar offline ou fora do Google Cloud |

## 1. Contêiner local (funciona com o modelo local)
`lms server start` e depois:

```shell
cp .env.example deploy_agent/.env
docker build -t adk-deploy-demo .
docker run --rm -p 127.0.0.1:8080:8080 \
  -e LM_STUDIO_API_BASE=http://host.docker.internal:1234/v1 \
  -e LM_STUDIO_API_KEY=lm-studio \
  adk-deploy-demo
curl http://localhost:8080/list-apps
```
`host.docker.internal` é como o contêiner acessa o Mac. O `.dockerignore` deixa o `.env` fora da imagem.

## Modelo na nuvem
Cloud Run, GKE e Agent Runtime **não enxergam o LM Studio do seu computador**. Para publicar, aponte `LLM_MODEL` para um modelo acessível de lá (ex.: um provedor LiteLLM com a chave em um gerenciador de segredos).

## 2. Cloud Run
```shell
adk deploy cloud_run \
  --project=$GOOGLE_CLOUD_PROJECT \
  --region=$GOOGLE_CLOUD_LOCATION \
  --service_name=$SERVICE_NAME \
  deploy_agent
```
- Pasta do agente com `__init__.py`, `agent.py` (`root_agent`) e `requirements.txt`.
- `--with_ui` publica a UI de desenvolvimento junto.
- Sem `--session_service_uri` e `--artifact_service_uri`, sessões e artifacts somem quando a instância é reciclada.
- Responda `N` para exigir autenticação no endpoint.
- Alternativa: `gcloud run deploy --source .` usando o `main.py` e o `Dockerfile` daqui.

## 3. GKE
```shell
adk deploy gke --project $GOOGLE_CLOUD_PROJECT --cluster_name $CLUSTER \
  --region $GOOGLE_CLOUD_LOCATION deploy_agent
```
O padrão cria um `Service` `ClusterIP` (só interno). `--service_type=LoadBalancer` expõe na internet.

## 4. Agent Runtime
```shell
adk deploy agent_engine --project=$PROJECT_ID --region=$LOCATION_ID \
  --display_name="My First Agent" deploy_agent
```
Caminho acelerado com CI/CD: `agents-cli` (ep 22).

> Deploy em nuvem pode gerar custo. Apague o serviço depois do vídeo.

## Roteiro do vídeo
1. As quatro opções.
2. Contêiner local com o modelo local.
3. Cloud Run com `adk deploy`.
4. GKE e Agent Runtime, e a limpeza no final.
