# Quickstart — UAV Bovine Re-ID Research App

## Goal
Validar ponta a ponta o fluxo mínimo do app em ambiente local.

## Prerequisites
- Docker / Docker Compose
- Python runtime do backend
- Node.js runtime do frontend
- Dados de exemplo:
  - 1 sessão
  - 1 missão de voo
  - 1 vídeo curto
  - 2 a 5 animais cadastrados
  - 1 encoder de teste
  - ground truth mínimo

## Steps

1. **Subir infraestrutura**
   ```bash
   docker compose up -d postgres redis minio
   ```

2. **Subir backend, workers e frontend**
   ```bash
   # backend
   cd backend
   uv sync
   uv run uvicorn src.main:app --reload

   # worker
   uv run python -m src.workers.main

   # frontend
   cd ../frontend
   npm install
   npm run dev
   ```

3. **Criar dados-base**
   - Criar sessão
   - Criar 2-5 animais
   - Criar missão de voo com metadados
   - Upload de vídeo

4. **Executar processing run**
   - Iniciar job com detector/tracker padrão
   - Confirmar que tracklets foram gerados
   - Revisar crops elegíveis

5. **Gerar embeddings**
   - Registrar encoder version
   - Rodar inferência sobre frames elegíveis
   - Confirmar embeddings persistidos

6. **Construir galeria**
   - Aprovar embeddings de enrollment
   - Criar gallery snapshot
   - Construir FAISS snapshot

7. **Executar identificação**
   - Selecionar um tracklet
   - Agregar embedding
   - Consultar índice
   - Verificar top-k, score e decisão open-set

8. **Criar experimento**
   - Definir comparação entre duas configurações
   - Rodar métricas de Rank-1, mAP, FAR/FRR, GSD e blur
   - Abrir relatório

9. **Exportar bundle**
   - Exportar manifest, métricas e evidências
   - Confirmar checksum e reprodutibilidade do pacote

## Validation Checklist

- [ ] Missão e vídeo aparecem vinculados corretamente
- [ ] Processing run percorre estados esperados
- [ ] Tracklets e crops elegíveis aparecem na UI
- [ ] Embeddings mostram encoder version associado
- [ ] Gallery snapshot e index snapshot são versionados
- [ ] Identificação exibe top-k vizinhos e decisão open-set
- [ ] Experimento exibe métricas transferíveis além de altura/velocidade
- [ ] Export bundle contém manifest e artefatos esperados
