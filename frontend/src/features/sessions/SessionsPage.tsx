import { FormEvent, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useAuth } from "../../app/auth";
import { QueryState } from "../../components/QueryState";
import { createSession, listSessions } from "../../lib/api";

export function SessionsPage() {
  const queryClient = useQueryClient();
  const { role } = useAuth();
  const [form, setForm] = useState({
    label: "",
    date_start: "",
    date_end: "",
    location: "",
    lighting_condition: "",
  });

  const sessionsQuery = useQuery({
    queryKey: ["sessions", role],
    queryFn: () => listSessions(role),
  });

  const mutation = useMutation({
    mutationFn: () =>
      createSession(role, {
        ...form,
        date_end: form.date_end || undefined,
        location: form.location || undefined,
        lighting_condition: form.lighting_condition || undefined,
      }),
    onSuccess: async () => {
      setForm({ label: "", date_start: "", date_end: "", location: "", lighting_condition: "" });
      await queryClient.invalidateQueries({ queryKey: ["sessions"] });
    },
  });

  function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    mutation.mutate();
  }

  return (
    <section className="page">
      <header className="page-header">
        <div>
          <h2>Sessions</h2>
          <p>Cada sessão agrupa o contexto experimental, iluminação e janela temporal de coleta.</p>
        </div>
      </header>

      <div className="panel-grid">
        <form className="panel form-grid" onSubmit={onSubmit}>
          <h3>Nova sessão</h3>
          <div className="field">
            <label htmlFor="session_label">Label</label>
            <input
              id="session_label"
              value={form.label}
              onChange={(event) => setForm((current) => ({ ...current, label: event.target.value }))}
              required
            />
          </div>
          <div className="two-columns">
            <div className="field">
              <label htmlFor="date_start">Início</label>
              <input
                id="date_start"
                type="datetime-local"
                value={form.date_start}
                onChange={(event) => setForm((current) => ({ ...current, date_start: event.target.value }))}
                required
              />
            </div>
            <div className="field">
              <label htmlFor="date_end">Fim</label>
              <input
                id="date_end"
                type="datetime-local"
                value={form.date_end}
                onChange={(event) => setForm((current) => ({ ...current, date_end: event.target.value }))}
              />
            </div>
            <div className="field">
              <label htmlFor="location">Local</label>
              <input
                id="location"
                value={form.location}
                onChange={(event) => setForm((current) => ({ ...current, location: event.target.value }))}
              />
            </div>
            <div className="field">
              <label htmlFor="lighting_condition">Iluminação</label>
              <input
                id="lighting_condition"
                value={form.lighting_condition}
                onChange={(event) =>
                  setForm((current) => ({ ...current, lighting_condition: event.target.value }))
                }
              />
            </div>
          </div>
          <button type="submit" disabled={mutation.isPending}>
            {mutation.isPending ? "Salvando..." : "Criar sessão"}
          </button>
        </form>

        <article className="panel">
          <h3>Timeline experimental</h3>
          <QueryState
            isLoading={sessionsQuery.isLoading}
            error={sessionsQuery.error instanceof Error ? sessionsQuery.error : null}
          />
          {sessionsQuery.data && sessionsQuery.data.length > 0 ? (
            <table className="table">
              <thead>
                <tr>
                  <th>Label</th>
                  <th>Início</th>
                  <th>Local</th>
                  <th>Iluminação</th>
                </tr>
              </thead>
              <tbody>
                {sessionsQuery.data.map((session) => (
                  <tr key={session.id}>
                    <td>{session.label}</td>
                    <td>{new Date(session.date_start).toLocaleString("pt-BR")}</td>
                    <td>{session.location ?? "N/D"}</td>
                    <td>{session.lighting_condition ?? "N/D"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : null}
          {sessionsQuery.data && sessionsQuery.data.length === 0 ? (
            <div className="empty-state">Nenhuma sessão criada ainda.</div>
          ) : null}
        </article>
      </div>
    </section>
  );
}
