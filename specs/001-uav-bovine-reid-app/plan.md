# Implementation Plan: UAV Bovine Re-ID Research App

**Branch**: `001-uav-bovine-reid-app` | **Date**: 2026-03-19 | **Spec**: `specs/001-uav-bovine-reid-app/spec.md`  
**Input**: Feature specification from `/specs/001-uav-bovine-reid-app/spec.md`  
**Note**: This plan materializa o manuscrito UAV-only em um app científico-operacional com foco em rastreabilidade, reprodutibilidade e analytics de voo.

## Summary

Construir uma aplicação web full-stack com backend Python, workers de processamento de vídeo/ML, frontend React e persistência híbrida para metadados, assets e índices vetoriais. O sistema deve operacionalizar todo o pipeline do manuscrito: ingestão → tracking → elegibilidade → embeddings → galeria → busca vetorial → open-set → analytics de voo → exportação científica.

## Technical Context

**Language/Version**: Python 3.12 (backend/workers), TypeScript 5.x (frontend)  
**Primary Dependencies**: FastAPI, Pydantic, SQLAlchemy, Alembic, Celery ou Dramatiq, Redis, PyTorch, OpenCV, detector/tracker pluggable, FAISS, React, Vite, TanStack Query, React Router  
**Storage**: PostgreSQL para metadados; S3/MinIO para vídeos/crops/export bundles; FAISS snapshots em armazenamento de objetos/volume persistente  
**Testing**: pytest, pytest-asyncio, httpx, Playwright, Vitest  
**Target Platform**: Linux server com CPU; suporte opcional a GPU CUDA para inferência mais rápida  
**Project Type**: Web application com backend + frontend + workers  
**Performance Goals**:
- upload e registro de missão sem timeout visível na UI
- identificação de um tracklet contra snapshot ativo em < 1 s p95 para galerias de pesquisa de porte laboratorial
- reprocessamento parcial sem reexecutar etapas concluídas
- renderização responsiva de telas de auditoria com top-k e crops
**Constraints**:
- reprodutibilidade científica
- zero mistura silenciosa entre versões de encoder/índice
- UAV-only
- jobs longos e retomáveis
- suporte a métricas transferíveis entre drones
**Scale/Scope**:
- dezenas a centenas de animais
- múltiplas sessões/missões por estudo
- vídeos longos processados assíncronamente
- experimentos comparativos com múltiplos encoders/configurações

## Constitution Check

### Before Phase 0 research
- **Scientific Traceability**: PASS — toda entidade central da arquitetura carrega vínculos de origem e versão.
- **Reproducibility First**: PASS — snapshots de galeria, índice e experimentos são tratados como artefatos versionados.
- **Modular CV/ML Pipeline**: PASS — detector, tracker, encoder e index backend entram como componentes plugáveis.
- **Safe Open-Set Decisions**: PASS — o fluxo prevê threshold absoluto, margem e auditoria do top-k.
- **Flight-Quality Metrics as First-Class Citizens**: PASS — o domínio modela GSD, blur, escala em pixels e quadros úteis.
- **Testability and Validation**: PASS — plano inclui testes unitários, integração e E2E.
- **UX for Scientific Audit**: PASS — telas dedicadas à inspeção humana e exportação de evidências.

### Re-check after Phase 1 design
Nenhuma violação prevista. Qualquer atalho que remova versionamento, auditoria ou separação entre plataforma específica e métrica transferível deverá entrar em Complexity Tracking.

## Project Structure

### Documentation (this feature)

```text
specs/001-uav-bovine-reid-app/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   └── api-openapi.yaml
└── tasks.md
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── api/
│   ├── core/
│   ├── db/
│   ├── domain/
│   ├── services/
│   ├── workers/
│   ├── pipelines/
│   │   ├── detection/
│   │   ├── tracking/
│   │   ├── crops/
│   │   ├── embeddings/
│   │   ├── gallery/
│   │   ├── search/
│   │   └── analytics/
│   └── schemas/
└── tests/
    ├── contract/
    ├── integration/
    └── unit/

frontend/
├── src/
│   ├── app/
│   ├── components/
│   ├── features/
│   │   ├── animals/
│   │   ├── missions/
│   │   ├── processing/
│   │   ├── gallery/
│   │   ├── identification/
│   │   ├── experiments/
│   │   └── exports/
│   └── lib/
└── tests/

infra/
├── docker/
├── compose/
└── scripts/
```

**Structure Decision**: Opção 2 (web application) foi escolhida porque o produto precisa de UI para auditoria, APIs para automação e workers separados para jobs de vídeo/ML.

## Phase 0 — Research and Architectural Decisions

1. Confirmar stack Python + FastAPI + workers + React como baseline.
2. Definir estratégia de processamento assíncrono e retomada de jobs.
3. Definir backend vetorial inicial como FAISS snapshot-based.
4. Definir formato de versionamento de encoder, galeria e índice.
5. Definir política de armazenamento de vídeo/crops e expiração.
6. Definir limites operacionais para datasets locais vs produção laboratorial.

## Phase 1 — Design Artifacts

### 1. Data Model
Modelar entidades do manuscrito:
- Animal
- Session
- FlightMission
- VideoAsset
- GroundTruthObservation
- ProcessingRun
- Detection
- Tracklet
- CropEvidence
- EncoderVersion
- EmbeddingVector
- GallerySnapshot
- VectorIndexSnapshot
- IdentityQuery
- IdentityDecision
- SpatialBinMetric
- ExperimentRun
- ExportBundle

### 2. Contracts
API REST inicial para:
- cadastro de animais/sessões/missões
- upload de vídeo e ingestão
- criação e monitoramento de processing runs
- revisão de tracklets/crops elegíveis
- gestão de encoders
- construção de galeria
- identificação open-set
- criação de experimentos
- exportação de relatórios

### 3. Core Algorithms to Encapsulate
- elegibilidade de frame `g_t`
- normalização do embedding
- agregação ponderada por tracklet
- score por identidade top-k
- decisão open-set
- cálculo de GSD/escala/blur observados
- cálculo de `Phi_b` e sugestão de janela espacial ótima
- função objetivo de otimização de voo

### 4. Security / Access
Papéis:
- Admin
- Researcher
- Annotator
Regras:
- somente Researcher/Admin podem marcar processamento como oficial
- somente Admin pode promover encoder/index para estado ativo
- Annotator não pode alterar métricas finais de experimento

## Phase 2 — Implementation Strategy

### Backend
- FastAPI para APIs síncronas de cadastro, consulta e orquestração.
- Worker queue para pipelines longos de vídeo e inferência.
- SQLAlchemy + Alembic para metadados relacionais.
- Serviço de assets para upload, checksums, storage URLs e manifests.
- Camada `pipelines/` desacoplada por interfaces.
- Camada `services/` para regras de negócio e versionamento.

### Frontend
- React + TypeScript para UX científica.
- TanStack Query para cache/API state.
- Páginas principais:
  - Dashboard
  - Animals / Sessions
  - Missions / Assets
  - Processing Runs
  - Tracklets & Evidence Review
  - Encoder Versions
  - Gallery & Index
  - Identification Audit
  - Experiments & Flight Analytics
  - Exports

### Worker Pipelines
1. **Ingestion pipeline**: valida ativo e prepara manifest.
2. **Detection pipeline**: frames → detections.
3. **Tracking pipeline**: detections → tracklets.
4. **Crop pipeline**: tracklets → crops + métricas de qualidade.
5. **Embedding pipeline**: crops elegíveis → embeddings.
6. **Gallery pipeline**: enrollment aprovados → gallery snapshot + index snapshot.
7. **Identification pipeline**: tracklet agregado → vizinhos + open-set decision.
8. **Experiment pipeline**: agregação de métricas por configuração, bin e estrato.

### State Transitions
- `VideoAsset`: uploaded → validated → ready → processing → processed / failed
- `ProcessingRun`: pending → running → partial_failed / completed / canceled
- `EncoderVersion`: draft → validated → active / archived
- `GallerySnapshot`: draft → built → published / archived
- `ExperimentRun`: draft → queued → running → completed / failed / exported

## Phase 3 — Validation Strategy

### Automated
- unit tests para fórmulas, thresholds, parsing, state transitions
- integration tests para APIs e workers
- contract tests do OpenAPI
- e2e tests para fluxos críticos na UI
- regression tests para comparabilidade de experimentos

### Manual
- quickstart com dataset reduzido
- revisão visual de tracklets, crops e decisões open-set
- verificação de export bundle reproduzível

## Phase 4 — Rollout Strategy

1. MVP científico:
   - cadastro
   - ingestão
   - processamento
   - embeddings
   - galeria
   - identificação open-set
2. Release analítico:
   - experimentos
   - métricas espaciais
   - otimização de voo
   - exportações consolidadas
3. Hardening:
   - permissões
   - observabilidade
   - UX de auditoria
   - performance

## Complexity Tracking

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|--------------------------------------|
| Backend + Frontend + Workers | jobs longos e UX de auditoria exigem separação de responsabilidades | monólito síncrono tornaria processamento frágil e UI bloqueante |
| PostgreSQL + Object Storage + FAISS snapshots | dados heterogêneos (metadados, binaries, vetores) exigem persistência diferenciada | armazenar tudo em um único banco dificultaria custo, desempenho e reprodutibilidade |
| Snapshot versioning para gallery/index | necessário para validade científica | índice mutável sem snapshot inviabiliza auditoria e repetibilidade |
