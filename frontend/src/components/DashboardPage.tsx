import { Link } from "react-router-dom";

export function DashboardPage() {
  return (
    <section className="page">
      <header className="page-header">
        <div>
          <h2>Scientific intake cockpit</h2>
          <p>Comece pelo cadastro de contexto experimental e avance para ingestao auditavel.</p>
        </div>
      </header>

      <div className="metrics">
        <article className="stats-card">
          <h3>US1 status</h3>
          <div className="metric-value">Live</div>
          <p className="muted">Animals, sessions, missions e upload de ativos conectados ao backend.</p>
        </article>
        <article className="stats-card">
          <h3>Scientific rule</h3>
          <div className="metric-value">No silent mix</div>
          <p className="muted">Missões incompletas ficam em `metadata_pending` e o ativo sobe com `pending_review`.</p>
        </article>
        <article className="stats-card">
          <h3>Next track</h3>
          <div className="metric-value">US2</div>
          <p className="muted">Processing runs, tracklets, crops e embeddings entram na próxima história.</p>
        </article>
      </div>

      <div className="panel-grid">
        <article className="panel">
          <h3>Execution order</h3>
          <p className="muted">
            Sessões definem contexto. Missões adicionam os parâmetros de voo. Uploads só ficam prontos
            para processamento oficial quando os metadados mínimos estiverem completos.
          </p>
        </article>
        <article className="panel">
          <h3>Start here</h3>
          <p className="muted">
            Cadastre o estudo em <Link to="/sessions">Sessions</Link>, crie os indivíduos em{" "}
            <Link to="/animals">Animals</Link>, abra a missão em <Link to="/missions">Missions</Link> e
            envie o vídeo em <Link to="/assets">Assets</Link>.
          </p>
        </article>
      </div>
    </section>
  );
}

