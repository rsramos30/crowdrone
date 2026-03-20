# UAV Bovine Re-ID Research App

Implementacao inicial do app UAV-only descrito em `specs/001-uav-bovine-reid-app/`.

## Estrutura

- `backend/`: API FastAPI, persistencia, auth, storage e testes.
- `frontend/`: app React para cadastro cientifico e ingestao inicial.
- `infra/compose/docker-compose.yml`: PostgreSQL, Redis e MinIO.
- `specs/`: especificacao, plano, contrato OpenAPI e backlog.

## Escopo implementado neste bootstrap

- scaffold completo de repositorio para backend, frontend, infra e CI;
- fundacao do backend com config, banco, auth por papel, storage e logging;
- fluxo inicial de US1 para `animals`, `sessions`, `missions` e `assets/upload`;
- shell de frontend com telas para cadastro e upload;
- testes de configuracao, auth, contrato e workflow de ingestao.

## Como rodar

```bash
cd infra/compose
docker compose up -d

cd ../../backend
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install -e .[dev]
uvicorn src.main:app --reload

cd ../frontend
npm install
npm run dev
```

Os artefatos originais do Spec Kit foram preservados em `specs/` e `.specify/`.
