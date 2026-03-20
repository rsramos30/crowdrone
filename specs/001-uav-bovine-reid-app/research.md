# Research Notes — UAV Bovine Re-ID Research App

## 1. Architectural decision: web app + worker architecture

### Decision
Adotar aplicação web com backend HTTP/API, workers de processamento assíncrono e frontend React.

### Why
- O pipeline inclui uploads, jobs longos, inferência e auditoria humana.
- O operador científico precisa visualizar estado intermediário, não apenas receber um arquivo final.
- A separação backend/frontend/worker reduz acoplamento entre UI e inferência.

### Consequences
- Precisamos de fila de jobs e monitoramento.
- O domínio deve modelar estados de execução explicitamente.
- O quickstart deve subir múltiplos serviços.

---

## 2. Programming language and ML ecosystem

### Decision
Usar Python no backend e nos workers.

### Why
- O pipeline do manuscrito depende de visão computacional, inferência, métricas e pesquisa experimental.
- Python minimiza atrito entre app operacional e scripts científicos.
- Facilita integração com PyTorch, OpenCV e bibliotecas de tracking/embeddings.

### Consequences
- Precisamos isolar bem dependências de ML.
- É importante manter interfaces estáveis para componentes com desempenho crítico.

---

## 3. Vector search backend

### Decision
Usar FAISS snapshot-based como backend inicial do índice vetorial.

### Why
- O manuscrito já assume FAISS ou equivalente.
- Snapshots versionados ajudam a congelar experimentos.
- Para pesquisa aplicada, o custo de operação é menor do que introduzir infraestrutura vetorial distribuída logo no MVP.

### Consequences
- Precisamos de manifestos e checksums de snapshot.
- Atualizações de galeria devem gerar nova versão do índice, não mutar silenciosamente a anterior.
- Uma camada de abstração deve permitir trocar por outro backend no futuro.

---

## 4. Separation of platform-specific vs transferable metrics

### Decision
Modelar explicitamente duas classes de variáveis:
1. variáveis específicas da plataforma (drone, sensor, lente, altura, velocidade, fps)
2. variáveis transferíveis (GSD, escala do animal em pixels, blur, quadros úteis, estabilidade temporal)

### Why
- Essa separação é central para o argumento científico do manuscrito.
- Evita que o app force uma interpretação enganosa de "altura ideal universal".

### Consequences
- APIs e relatórios devem sempre carregar ambas as camadas.
- O modelo de dados precisa preservar origem e cálculo das métricas derivadas.

---

## 5. Open-set by design

### Decision
A decisão final de identidade será retrieval-first e open-set, com threshold absoluto e margem para a segunda hipótese.

### Why
- O problema cresce por galeria e não por classe fechada.
- Em reidentificação animal, false acceptance é especialmente danoso.
- O usuário científico precisa ver evidências, não apenas um rótulo.

### Consequences
- A UI precisa exibir top-k vizinhos e scores.
- O domínio precisa registrar reason codes de rejeição.
- Testes precisam cobrir falsos positivos e casos inconclusivos.

---

## 6. Enrollment curation as a first-class workflow

### Decision
O enrollment não será implícito. Haverá fluxo explícito de aprovação de evidências para galeria.

### Why
- O manuscrito depende de enrollment com qualidade controlada.
- Misturar toda evidência disponível na galeria compromete validade do estudo.

### Consequences
- A UI precisa suportar revisão/curadoria.
- Embeddings devem ter status: candidate / approved / rejected.
- A construção da galeria deve declarar o conjunto exato de vetores usados.

---

## 7. Pluggable detector/tracker/encoder

### Decision
Definir interfaces internas para detector, tracker, cropper e encoder.

### Why
- A contribuição do sistema está no protocolo e na auditabilidade, não em um único backbone.
- Precisamos comparar frozen vs adapted encoder sem reescrever toda a aplicação.

### Consequences
- Componentes devem depender de contratos internos.
- O versionamento do encoder precisa ser entidade de domínio.
- Tasks devem incluir smoke tests para troca de backend/modelo.

---

## 8. Experimental analytics inside the app

### Decision
O app deve calcular experimentos, ablations e métricas do manuscrito, não apenas expor dados brutos.

### Why
- O objetivo é transformar o manuscrito em ferramenta operacional.
- Sem camada analítica, o usuário ainda dependeria de notebooks paralelos para concluir o estudo.

### Consequences
- Precisamos de modelos para ExperimentRun, metric aggregation e export bundles.
- Precisamos garantir que os cálculos sejam reproduzíveis e estratificáveis.
