# Project Constitution

## 1. Scientific Traceability
Toda decisão computacional relevante MUST ser rastreável até uma entrada observável, uma versão de modelo e um artefato persistido.
- Nenhum embedding, score, identidade prevista ou métrica agregada pode existir sem referência a vídeo, missão, sessão, encoder, parâmetros de voo e timestamp.
- Toda transformação do pipeline MUST gerar logs estruturados e auditáveis.
- Resultados exportados MUST indicar dataset, filtros, thresholds e versão do índice vetorial utilizados.

**Rationale**: O sistema serve simultaneamente como produto interno e instrumento metodológico. Sem rastreabilidade, não há validade científica.

## 2. Reproducibility First
O sistema MUST privilegiar reprodutibilidade sobre conveniência.
- Extrações, índices vetoriais e relatórios MUST ser versionados e reexecutáveis.
- Jobs MUST ser idempotentes sempre que possível.
- Configurações experimentais MUST ser persistidas como entidades de domínio, não apenas como variáveis de ambiente soltas.

**Rationale**: O manuscrito depende de comparações entre encoders, voos e filtros. Isso exige repetibilidade forte.

## 3. Modular CV/ML Pipeline
O pipeline MUST ser modular e substituível em cada etapa.
- Detector, tracker, cropper, encoder, index backend e regras open-set MUST ser componentes desacoplados por interfaces estáveis.
- Nenhum backbone específico pode ficar hard-coded no fluxo principal.
- O app MUST permitir comparar configuração congelada versus adaptada ao domínio sem reescrever o orquestrador.

**Rationale**: A contribuição do projeto não depende de um único modelo; depende do protocolo e da comparabilidade.

## 4. Safe Open-Set Decisions
O sistema MUST preferir resposta inconclusiva a falso positivo de identidade quando a evidência for insuficiente.
- Decisão final MUST suportar threshold absoluto e margem sobre a segunda melhor hipótese.
- Interfaces MUST deixar claro quando a saída for "unknown" ou "inconclusive".
- O sistema MUST registrar evidências recuperadas, não apenas a etiqueta final.

**Rationale**: Em reidentificação animal, erro de identidade custa mais do que rejeição temporária.

## 5. Flight-Quality Metrics as First-Class Citizens
Parâmetros absolutos de voo MUST ser acompanhados por métricas transferíveis de formação da imagem.
- O domínio MUST modelar GSD, escala corporal em pixels, blur aparente, quadros úteis e estabilidade temporal.
- Relatórios MUST apresentar plataforma específica e regime visual estimado.
- Analytics de voo MUST permitir comparação entre configurações que gerem regimes visuais equivalentes.

**Rationale**: O objetivo científico é generalizar além de um único drone.

## 6. Testability and Validation
Toda capacidade central MUST ter teste automatizado e cenário de validação manual.
- Regras de decisão, agregação, métricas e parsing de metadados MUST ter testes unitários.
- Fluxos de API e jobs críticos MUST ter testes de integração.
- O quickstart MUST cobrir uma execução ponta a ponta com dados de exemplo.

**Rationale**: O sistema precisa ser confiável para publicação e evolução contínua.

## 7. UX for Scientific Audit
A interface MUST expor contexto suficiente para revisão humana.
- O usuário deve conseguir inspecionar frames elegíveis, embeddings associados, vizinhos recuperados e thresholds aplicados.
- Mudanças de encoder ou índice MUST ser visíveis nas telas de resultados.
- Exportações MUST ser reproduzíveis e amigáveis para relatório científico.

**Rationale**: O valor do app não está apenas em rodar o pipeline, mas em permitir análise crítica dos resultados.

## Governance
- Esta constituição prevalece sobre conveniência local de implementação.
- Toda mudança em arquitetura, domínio ou fluxo que viole um princípio MUST ser registrada em `plan.md` na seção de Complexidade Tracking.
- Alterações desta constituição exigem atualização coordenada de `spec.md`, `plan.md`, `tasks.md` e contratos.
