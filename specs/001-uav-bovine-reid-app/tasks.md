---
description: "Task list for UAV Bovine Re-ID Research App"
---
# Tasks: UAV Bovine Re-ID Research App

**Input**: Design documents from `/specs/001-uav-bovine-reid-app/`  
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/api-openapi.yaml  
**Tests**: Testes são obrigatórios neste projeto devido aos requisitos de reprodutibilidade científica e auditabilidade.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel
- **[Story]**: US1, US2, US3, US4, US5

## Phase 1: Setup (Shared Infrastructure)

- [ ] T001 Create repository structure `backend/`, `frontend/`, `infra/`, `.specify/`, `specs/`
- [ ] T002 Initialize backend project and dependency management in `backend/`
- [ ] T003 [P] Initialize frontend project and dependency management in `frontend/`
- [ ] T004 [P] Add Docker Compose for PostgreSQL, Redis and MinIO in `infra/compose/`
- [ ] T005 [P] Configure linting/formatting/type-checking for backend and frontend
- [ ] T006 Add environment configuration scaffolding and secrets templates
- [ ] T007 Add CI pipeline skeleton for backend tests, frontend tests and contract validation

---

## Phase 2: Foundational (Blocking Prerequisites)

- [ ] T008 Create database base configuration and session management in `backend/src/db/`
- [ ] T009 [P] Add Alembic migration scaffolding in `backend/`
- [ ] T010 [P] Implement object storage adapter for videos/crops/exports in `backend/src/core/storage/`
- [ ] T011 [P] Implement job queue bootstrap and worker entrypoint in `backend/src/workers/`
- [ ] T012 [P] Implement domain event/logging infrastructure in `backend/src/core/logging/`
- [ ] T013 Implement authentication, authorization and role model in `backend/src/core/auth/`
- [ ] T014 [P] Implement base API app, router registry and error handling in `backend/src/api/`
- [ ] T015 [P] Implement vector-index abstraction and FAISS adapter contract in `backend/src/pipelines/search/`
- [ ] T016 [P] Add API contract validation setup in `backend/tests/contract/`
- [ ] T017 Add frontend app shell, routing, auth state and layout in `frontend/src/app/`
- [ ] T018 Add shared backend domain enums/statuses for runs, encoders, galleries and experiments
- [ ] T019 Create foundational unit tests for config, auth and status transitions

**Checkpoint**: Foundation ready

---

## Phase 3: User Story 1 - Cadastro científico e ingestão de dados (Priority: P1)

**Goal**: Cadastrar entidades científicas e vídeos com metadados consistentes.

**Independent Test**: Usuário cria sessão, animais, missão e upload de vídeo válido pela UI ou API.

### Tests for User Story 1

- [ ] T020 [P] [US1] Contract tests for `/animals`, `/sessions`, `/missions`, `/assets/upload`
- [ ] T021 [P] [US1] Integration tests for end-to-end mission creation and upload workflow
- [ ] T022 [P] [US1] Frontend E2E test for cadastro de animais/sessão/missão

### Implementation for User Story 1

- [ ] T023 [P] [US1] Implement `Animal` model, schema and repository in `backend/src/domain/animals/`
- [ ] T024 [P] [US1] Implement `Session` model, schema and repository in `backend/src/domain/sessions/`
- [ ] T025 [P] [US1] Implement `FlightMission` model, schema and repository in `backend/src/domain/missions/`
- [ ] T026 [P] [US1] Implement `VideoAsset` model, schema and repository in `backend/src/domain/assets/`
- [ ] T027 [US1] Implement ground-truth observation model and validation service in `backend/src/domain/ground_truth/`
- [ ] T028 [US1] Implement mission metadata validation service in `backend/src/services/missions/validation.py`
- [ ] T029 [US1] Implement API endpoints for animals, sessions and missions in `backend/src/api/routes/`
- [ ] T030 [US1] Implement multipart upload endpoint and storage persistence in `backend/src/api/routes/assets.py`
- [ ] T031 [US1] Implement frontend pages/forms for Animals, Sessions, Missions and Asset Upload
- [ ] T032 [US1] Add mission detail screen with metadata completeness status in `frontend/src/features/missions/`

**Checkpoint**: Cadastro e ingestão funcionais

---

## Phase 4: User Story 2 - Pipeline visual e geração de embeddings (Priority: P1)

**Goal**: Transformar vídeo bruto em tracklets, crops elegíveis e embeddings versionados.

**Independent Test**: Um processing run conclui e gera artefatos persistidos.

### Tests for User Story 2

- [ ] T033 [P] [US2] Unit tests for frame eligibility rule `g_t`
- [ ] T034 [P] [US2] Unit tests for embedding normalization and quality weighting
- [ ] T035 [P] [US2] Integration test for processing run state machine
- [ ] T036 [P] [US2] Integration test for detection → tracking → crop → embedding pipeline
- [ ] T037 [P] [US2] Frontend E2E test for launching and monitoring a processing run

### Implementation for User Story 2

- [ ] T038 [P] [US2] Implement `ProcessingRun` model/service/state transitions in `backend/src/domain/processing/`
- [ ] T039 [P] [US2] Implement `Detection` model and persistence in `backend/src/domain/detections/`
- [ ] T040 [P] [US2] Implement `Tracklet` model and persistence in `backend/src/domain/tracklets/`
- [ ] T041 [P] [US2] Implement `CropEvidence` model and persistence in `backend/src/domain/crops/`
- [ ] T042 [P] [US2] Implement `EncoderVersion` model and repository in `backend/src/domain/encoders/`
- [ ] T043 [P] [US2] Implement `EmbeddingVector` model and persistence in `backend/src/domain/embeddings/`
- [ ] T044 [US2] Implement detector interface and baseline adapter in `backend/src/pipelines/detection/`
- [ ] T045 [US2] Implement tracker interface and baseline adapter in `backend/src/pipelines/tracking/`
- [ ] T046 [US2] Implement crop extraction/orientation/elegibility pipeline in `backend/src/pipelines/crops/`
- [ ] T047 [US2] Implement embedding encoder interface and baseline inference service in `backend/src/pipelines/embeddings/`
- [ ] T048 [US2] Implement worker orchestration for processing runs in `backend/src/workers/jobs/processing.py`
- [ ] T049 [US2] Implement API endpoints for processing runs and encoder versions
- [ ] T050 [US2] Implement frontend screens for Processing Runs, Tracklets, Crop Evidence and Encoder Versions
- [ ] T051 [US2] Add resume/retry support for partial failures in worker orchestration

**Checkpoint**: Pipeline visual e embeddings funcionais

---

## Phase 5: User Story 3 - Galeria, busca vetorial e decisão open-set (Priority: P1)

**Goal**: Construir galeria, consultar índice e produzir decisão auditável.

**Independent Test**: Usuário constrói snapshot, roda consulta e vê top-k + decisão final.

### Tests for User Story 3

- [ ] T052 [P] [US3] Unit tests for aggregated tracklet embedding
- [ ] T053 [P] [US3] Unit tests for identity scoring and open-set decision rule
- [ ] T054 [P] [US3] Integration test for gallery snapshot + FAISS build
- [ ] T055 [P] [US3] Integration test for tracklet identification query
- [ ] T056 [P] [US3] Frontend E2E test for auditing an identity decision

### Implementation for User Story 3

- [ ] T057 [P] [US3] Implement `GallerySnapshot` model/service in `backend/src/domain/gallery/`
- [ ] T058 [P] [US3] Implement `VectorIndexSnapshot` model/service in `backend/src/domain/indexes/`
- [ ] T059 [P] [US3] Implement `IdentityQuery` and `IdentityDecision` models/services in `backend/src/domain/identification/`
- [ ] T060 [US3] Implement enrollment approval workflow in `backend/src/services/gallery/curation.py`
- [ ] T061 [US3] Implement gallery build pipeline and manifest generation in `backend/src/pipelines/gallery/`
- [ ] T062 [US3] Implement FAISS snapshot builder and loader in `backend/src/pipelines/search/faiss_adapter.py`
- [ ] T063 [US3] Implement tracklet embedding aggregation and query service in `backend/src/services/identification/query_service.py`
- [ ] T064 [US3] Implement open-set decision service with thresholds and reason codes in `backend/src/services/identification/open_set.py`
- [ ] T065 [US3] Implement API endpoints for gallery snapshots, index builds and identification queries
- [ ] T066 [US3] Implement frontend screens for Gallery, Enrollment Review and Identification Audit
- [ ] T067 [US3] Expose top-k evidence and reason codes in UI and export manifests

**Checkpoint**: Retrieval e open-set funcionais

---

## Phase 6: User Story 4 - Analytics de janela espacial, voo e experimentos (Priority: P2)

**Goal**: Calcular métricas científicas e comparar configurações.

**Independent Test**: Usuário roda experimento e obtém relatório com métricas de re-ID e métricas transferíveis.

### Tests for User Story 4

- [ ] T068 [P] [US4] Unit tests for GSD/blur/scale metric calculations
- [ ] T069 [P] [US4] Unit tests for `Phi_b` and window selection
- [ ] T070 [P] [US4] Integration test for experiment run aggregation
- [ ] T071 [P] [US4] Frontend E2E test for experiment creation and report visualization

### Implementation for User Story 4

- [ ] T072 [P] [US4] Implement `ExperimentRun` model and repository in `backend/src/domain/experiments/`
- [ ] T073 [P] [US4] Implement `SpatialBinMetric` model and repository in `backend/src/domain/analytics/`
- [ ] T074 [US4] Implement flight-quality metrics service in `backend/src/pipelines/analytics/flight_metrics.py`
- [ ] T075 [US4] Implement re-ID metrics service in `backend/src/pipelines/analytics/reid_metrics.py`
- [ ] T076 [US4] Implement spatial-bin and optimal-window analytics in `backend/src/pipelines/analytics/spatial.py`
- [ ] T077 [US4] Implement experiment orchestration worker in `backend/src/workers/jobs/experiments.py`
- [ ] T078 [US4] Implement API endpoints for experiments and reports
- [ ] T079 [US4] Implement frontend screens for experiment creation, comparison tables and analytics charts
- [ ] T080 [US4] Add stratified report views by session, identity and platform vs transferable metrics

**Checkpoint**: Analytics e otimização de voo funcionais

---

## Phase 7: User Story 5 - Auditoria, exportação e reprodutibilidade (Priority: P3)

**Goal**: Exportar bundles reproduzíveis e trilhas de auditoria.

**Independent Test**: Usuário exporta bundle de experimento e reabre trilha de evidências.

### Tests for User Story 5

- [ ] T081 [P] [US5] Integration test for export bundle generation
- [ ] T082 [P] [US5] Unit tests for manifest integrity/checksum generation
- [ ] T083 [P] [US5] Frontend E2E test for export workflow and audit trail visualization

### Implementation for User Story 5

- [ ] T084 [P] [US5] Implement `ExportBundle` model/service in `backend/src/domain/exports/`
- [ ] T085 [US5] Implement export manifest generator in `backend/src/services/exports/manifest.py`
- [ ] T086 [US5] Implement experiment bundle builder and storage persistence in `backend/src/services/exports/builder.py`
- [ ] T087 [US5] Implement API endpoint for exports and artifact retrieval
- [ ] T088 [US5] Implement frontend screens for export queue and audit bundle details
- [ ] T089 [US5] Add immutable references to encoder/index/threshold snapshots in export manifests

**Checkpoint**: Exportação científica funcional

---

## Phase 8: Polish & Cross-Cutting Concerns

- [ ] T090 [P] Add observability dashboards/log correlation for long-running jobs
- [ ] T091 [P] Harden permission boundaries for Admin / Researcher / Annotator
- [ ] T092 [P] Optimize heavy list/detail queries and pagination
- [ ] T093 [P] Add regression fixtures for reproducibility across reruns
- [ ] T094 [P] Finalize quickstart validation and developer docs
- [ ] T095 [P] Review OpenAPI vs implemented routes and close contract drift
- [ ] T096 [P] Add final UI polish for evidence inspection and analytics readability

---

## Dependencies & Execution Order

### Phase Dependencies
- Setup (Phase 1) → Foundational (Phase 2)
- Foundational blocks all user stories
- US1, US2, US3 depend on Foundational
- US4 depends on US2 and US3
- US5 depends on US3 and US4
- Polish depends on all desired stories complete

### User Story Dependencies
- **US1**: independent after Foundational
- **US2**: depends on asset ingestion from US1
- **US3**: depends on embeddings from US2
- **US4**: depends on completed outputs from US2 and US3
- **US5**: depends on experiment and identification outputs

### Parallel Opportunities
- Backend foundational infra tasks can run in parallel with frontend shell tasks
- Within US2, model entities and pipeline adapters can be split in parallel
- Within US3, gallery/index and open-set services can progress in parallel after shared models
- Within US4, metric calculators and frontend report UI can progress in parallel after API contracts stabilize

## Implementation Strategy

### MVP First
1. Phase 1 + 2
2. US1
3. US2
4. US3
5. Validate end-to-end scientific MVP

### Incremental Delivery
1. MVP científico com cadastro + pipeline + retrieval
2. Analytics de experimento
3. Exportação e hardening

## Notes
- Qualquer atalho que elimine snapshot/versionamento viola a constituição.
- Preferir adaptadores plugáveis a lógica hard-coded por modelo.
- O sistema deve continuar explicitamente UAV-only.
