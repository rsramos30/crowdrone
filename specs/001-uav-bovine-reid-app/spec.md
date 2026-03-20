# Feature Specification: UAV Bovine Re-ID Research App

**Feature Branch**: `001-uav-bovine-reid-app`  
**Created**: 2026-03-19  
**Status**: Draft  
**Input**: User description: "Transformar o manuscrito metodológico UAV-only em um app que realize ingestão, tracking, extração de embeddings, construção de galeria, busca vetorial, decisão open-set e otimização do plano de voo."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Cadastro científico e ingestão de dados (Priority: P1)

Como pesquisador responsável pelo experimento, eu quero cadastrar animais, sessões, missões de voo, vídeos e ground truth, para que todo processamento posterior tenha rastreabilidade científica e contexto operacional completos.

**Why this priority**: Sem cadastro consistente de entidades, metadados e vídeo não existe pipeline reproduzível nem base auditável para reidentificação.

**Independent Test**: Um usuário consegue criar uma missão, subir um vídeo com metadados de voo, associar animais/sessão e visualizar o ativo pronto para processamento sem depender das demais histórias.

**Acceptance Scenarios**:
1. **Given** um novo experimento sem dados, **When** o usuário cadastra animais, uma sessão e uma missão de voo com vídeo e parâmetros de aquisição, **Then** o sistema persiste as entidades e vincula o vídeo ao contexto correto.
2. **Given** um vídeo com metadados incompletos, **When** o upload é concluído, **Then** o sistema marca o ativo como pendente de revisão e bloqueia processamento científico até completar os campos obrigatórios.
3. **Given** uma missão já cadastrada, **When** o usuário importa anotações de ground truth, **Then** o sistema valida consistência de identidade, tempo e sessão antes de aceitar a importação.

---

### User Story 2 - Pipeline visual e geração de embeddings (Priority: P1)

Como analista de visão computacional, eu quero processar vídeos em jobs reexecutáveis que executem detecção, tracking, recorte orientado, filtro de elegibilidade e geração de embeddings versionados, para transformar vídeo bruto em evidências vetoriais utilizáveis.

**Why this priority**: O núcleo metodológico do manuscrito depende dessa cadeia operacional completa; sem ela o app não materializa a contribuição científica.

**Independent Test**: Um vídeo válido pode ser processado em background até produzir tracklets, crops elegíveis e embeddings associados a uma versão específica de encoder.

**Acceptance Scenarios**:
1. **Given** um vídeo pronto para processamento e uma configuração de pipeline válida, **When** o usuário inicia um job, **Then** o sistema cria tarefas de processamento, rastreia progresso e produz tracklets persistidos.
2. **Given** tracklets produzidos, **When** a etapa de elegibilidade é aplicada, **Then** apenas frames que satisfaçam thresholds de confiança, oclusão, blur e orientação são marcados como evidência de identidade.
3. **Given** frames elegíveis e uma versão de encoder ativa, **When** a inferência termina, **Then** o sistema armazena embeddings L2-normalizados vinculados ao encoder, crop, missão e configuração do pipeline.

---

### User Story 3 - Galeria, busca vetorial e decisão open-set (Priority: P1)

Como pesquisador de reidentificação, eu quero construir a galeria por indivíduo, consultar tracklets contra um índice vetorial e auditar a decisão open-set, para identificar bovinos com evidência explícita e rejeitar casos inconclusivos.

**Why this priority**: O valor científico do app depende da capacidade de transformar embeddings em hipótese de identidade com recuperação de evidências e rejeição segura.

**Independent Test**: O usuário consegue selecionar dados de enrollment, construir uma galeria, consultar um tracklet e receber score, vizinhos recuperados, rótulo proposto e motivo da aceitação/rejeição.

**Acceptance Scenarios**:
1. **Given** embeddings de enrollment aprovados, **When** o usuário constrói uma galeria, **Then** o sistema gera um índice vetorial versionado e registra quais vetores foram incluídos.
2. **Given** um tracklet com embedding agregado, **When** o usuário executa a identificação, **Then** o sistema retorna top-k vizinhos, scores por identidade e a decisão final conforme threshold absoluto e margem mínima.
3. **Given** um caso com score insuficiente ou hipótese ambígua, **When** a identificação é calculada, **Then** o sistema responde `unknown` ou `inconclusive` e preserva as evidências recuperadas para auditoria.

---

### User Story 4 - Analytics de janela espacial, voo e experimentos (Priority: P2)

Como líder do estudo, eu quero comparar configurações de voo, encoder e filtros, calcular métricas do manuscrito e encontrar o envelope operacional mais favorável, para transformar o app em ferramenta de avaliação metodológica e não apenas de processamento.

**Why this priority**: Essa história operacionaliza a contribuição original sobre plano de voo e variáveis transferíveis entre drones.

**Independent Test**: O usuário consegue executar um experimento comparativo entre configurações, visualizar métricas por missão/bin e exportar um relatório com Rank-1, mAP, AUC open-set, GSD, blur e quadros úteis.

**Acceptance Scenarios**:
1. **Given** múltiplas missões com configurações distintas, **When** o usuário define um experimento, **Then** o sistema calcula métricas agregadas e estratificadas por sessão, identidade e condição de voo.
2. **Given** dados processados por bins espaciais, **When** o usuário solicita análise da janela ótima, **Then** o sistema calcula discriminabilidade espacial, estabilidade temporal e sugere janelas candidatas.
3. **Given** duas plataformas com alturas diferentes, **When** o usuário compara regimes visuais equivalentes, **Then** o sistema destaca métricas transferíveis e evita tratar altitude absoluta como variável universal.

---

### User Story 5 - Auditoria, exportação e reprodutibilidade (Priority: P3)

Como autor do artigo, eu quero exportar logs, tabelas, parâmetros, artefatos e relatórios reexecutáveis, para auditar resultados e reutilizá-los em manuscritos, apêndices e revisões.

**Why this priority**: O manuscrito depende de evidência rastreável e comparável ao longo do tempo.

**Independent Test**: O usuário consegue exportar um pacote contendo configurações, métricas, identidade prevista, vizinhos recuperados e referências a encoder/índice para um experimento específico.

**Acceptance Scenarios**:
1. **Given** um experimento concluído, **When** o usuário exporta os resultados, **Then** o sistema gera arquivos tabulares e manifestos com configuração, métricas e links para artefatos.
2. **Given** uma decisão de identidade específica, **When** o usuário abre a trilha de auditoria, **Then** o sistema exibe missão, tracklet, crops elegíveis, versão do encoder, índice vetorial e evidências recuperadas.
3. **Given** uma reexecução do mesmo experimento com artefatos congelados, **When** o usuário roda novamente, **Then** o sistema produz resultados equivalentes ou reporta explicitamente qualquer divergência.

### Edge Cases

- O que acontece quando o vídeo chega sem altitude real, fps confiável ou timestamp consistente?
- Como o sistema lida com tracklets muito curtos para agregação temporal robusta?
- Como o sistema responde quando o encoder muda, mas a galeria ainda está em versão anterior?
- O que acontece quando o mesmo animal está com ground truth conflitante em sessões distintas?
- Como o sistema evita contaminar o enrollment com frames de baixa qualidade?
- Como o sistema lida com falhas parciais de jobs longos, como detecção concluída mas embeddings interrompidos?
- Como o sistema compara missões de drones diferentes sem impor equivalência enganosa por altitude absoluta?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: O sistema MUST cadastrar animais, sessões, missões de voo, vídeos, parâmetros da plataforma UAV e anotações de ground truth.
- **FR-002**: O sistema MUST exigir metadados científicos mínimos antes de permitir processamento oficial de uma missão.
- **FR-003**: O sistema MUST ingerir vídeos e armazenar ativos brutos em repositório durável com checksum e trilha de origem.
- **FR-004**: O sistema MUST executar o pipeline track-by-detection em jobs assíncronos e reexecutáveis.
- **FR-005**: O sistema MUST persistir detecções, tracklets e recortes orientados ou axis-aligned com metadados temporais e geométricos.
- **FR-006**: O sistema MUST calcular elegibilidade de frame usando thresholds configuráveis de confiança, oclusão, blur e orientação.
- **FR-007**: O sistema MUST gerar embeddings a partir de recortes elegíveis usando encoder versionado.
- **FR-008**: O sistema MUST suportar pelo menos dois modos de encoder: congelado e adaptado ao domínio.
- **FR-009**: O sistema MUST normalizar embeddings e registrar dimensão, checksum do modelo e configuração de inferência.
- **FR-010**: O sistema MUST permitir aprovação explícita de embeddings para enrollment.
- **FR-011**: O sistema MUST construir galerias por identidade a partir de embeddings aprovados e manter snapshots versionados.
- **FR-012**: O sistema MUST consultar embeddings agregados de tracklet contra índice vetorial e recuperar top-k vizinhos.
- **FR-013**: O sistema MUST calcular scores por identidade e aplicar decisão open-set com threshold absoluto e margem mínima.
- **FR-014**: O sistema MUST registrar, para cada decisão, as evidências recuperadas, o score final e o motivo da aceitação ou rejeição.
- **FR-015**: O sistema MUST calcular métricas de reidentificação como Rank-1, mAP, Recall@K, FAR, FRR e AUC de rejeição.
- **FR-016**: O sistema MUST calcular métricas transferíveis de formação da imagem, incluindo GSD observado, escala corporal em pixels, blur aparente, quadros úteis e estabilidade temporal.
- **FR-017**: O sistema MUST calcular métricas espaciais por bin e suportar seleção de janela espacial ótima.
- **FR-018**: O sistema MUST suportar criação e execução de experimentos comparativos entre configurações de voo, encoder, filtros e indexação.
- **FR-019**: O sistema MUST estratificar resultados por sessão, identidade, condição de iluminação e plataforma.
- **FR-020**: O sistema MUST permitir exportação de relatórios, tabelas, manifestos de configuração e trilhas de auditoria.
- **FR-021**: O sistema MUST impedir mistura silenciosa entre versões de encoder, galerias e índices incompatíveis.
- **FR-022**: O sistema MUST permitir reprocessamento parcial a partir de checkpoints intermediários.
- **FR-023**: O sistema MUST oferecer interface para inspeção humana de missões, tracklets, crops, vizinhos recuperados e métricas.
- **FR-024**: O sistema MUST manter histórico de thresholds e parâmetros experimentais utilizados em cada execução.
- **FR-025**: O sistema MUST diferenciar claramente métricas específicas da plataforma de métricas transferíveis entre drones.
- **FR-026**: O sistema MUST suportar controle de acesso por papéis ao menos para administrador, pesquisador e anotador.
- **FR-027**: O sistema MUST registrar falhas parciais de jobs e permitir retomada segura.
- **FR-028**: O sistema MUST disponibilizar API para integração com scripts científicos e pipelines de treinamento externos.
- **FR-029**: O sistema MUST permitir marcar resultados como “exploratórios” ou “oficiais” para separar prototipagem de avaliação principal.
- **FR-030**: O sistema MUST manter compatibilidade com cenário UAV-only e não depender de câmeras fixas ou outros sensores externos.

### Key Entities *(include if feature involves data)*

- **Animal**: bovino individual com identificadores de campo, atributos opcionais e status de elegibilidade para enrollment.
- **Session**: contexto experimental/coleta que agrupa animais, condições ambientais e períodos de observação.
- **FlightMission**: execução de voo com plataforma, câmera, gimbal, altitude, velocidade, fps e demais parâmetros de aquisição.
- **VideoAsset**: arquivo bruto de vídeo, checksum, duração, origem, status de ingestão e vínculos com missão.
- **GroundTruthObservation**: anotação validada sobre identidade, intervalo temporal e contexto de validação.
- **ProcessingRun**: execução versionada do pipeline sobre um vídeo ou subconjunto.
- **Detection**: observação por frame com bbox/obb, score e atributos geométricos.
- **Tracklet**: sequência temporal de detecções associadas ao mesmo alvo.
- **CropEvidence**: recorte derivado de uma detecção, com métricas de qualidade e elegibilidade.
- **EncoderVersion**: modelo de embeddings com checksum, modo (frozen/adapted), dimensão e parâmetros de inferência.
- **EmbeddingVector**: vetor derivado de um crop elegível, associado ao encoder e metadados da missão.
- **GallerySnapshot**: conjunto versionado de embeddings aprovados para enrollment.
- **VectorIndexSnapshot**: índice vetorial materializado a partir de uma galeria específica.
- **IdentityQuery**: consulta de um tracklet ou embedding agregado contra o índice vetorial.
- **IdentityDecision**: resultado open-set com score, margem, hipótese top-1, top-k e justificativa.
- **SpatialBinMetric**: métrica agregada por trecho espacial da passagem.
- **ExperimentRun**: comparação formal entre configurações, thresholds e datasets.
- **ExportBundle**: pacote de artefatos exportados para auditoria ou publicação.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Um pesquisador consegue cadastrar uma missão completa com vídeo e metadados obrigatórios em menos de 10 minutos sem intervenção técnica.
- **SC-002**: O app processa um vídeo de missão de ponta a ponta sem perda de rastreabilidade entre vídeo, tracklet, crop, embedding e decisão final.
- **SC-003**: Toda decisão de identidade exibida na UI apresenta top-k vizinhos, versão do encoder, snapshot do índice e thresholds aplicados.
- **SC-004**: O sistema consegue reexecutar um processamento oficial com a mesma configuração e reproduzir os mesmos artefatos versionados ou relatar divergência explicitamente.
- **SC-005**: O app permite comparar pelo menos duas configurações de voo/encoder e exportar relatório com métricas de re-ID e métricas transferíveis.
- **SC-006**: A construção de galeria e a consulta open-set são executáveis sem dependência de classificador fechado por indivíduo.
- **SC-007**: O usuário consegue identificar, na interface, por que um resultado foi aceito, rejeitado ou marcado como inconclusivo.
- **SC-008**: O pacote exportado de um experimento contém informação suficiente para compor tabelas e figuras do manuscrito sem reprocessamento manual de logs.
