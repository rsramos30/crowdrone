import { FormEvent, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useAuth } from "../../app/auth";
import { Badge } from "../../components/Badge";
import { QueryState } from "../../components/QueryState";
import { createAnimal, listAnimals } from "../../lib/api";

export function AnimalsPage() {
  const queryClient = useQueryClient();
  const { role } = useAuth();
  const [form, setForm] = useState({
    field_tag: "",
    name: "",
    breed: "",
    sex: "",
  });

  const animalsQuery = useQuery({
    queryKey: ["animals", role],
    queryFn: () => listAnimals(role),
  });

  const mutation = useMutation({
    mutationFn: () => createAnimal(role, form),
    onSuccess: async () => {
      setForm({ field_tag: "", name: "", breed: "", sex: "" });
      await queryClient.invalidateQueries({ queryKey: ["animals"] });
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
          <h2>Animals</h2>
          <p>Registro dos bovinos individuais que podem virar truth ou enrollment.</p>
        </div>
      </header>

      <div className="panel-grid">
        <form className="panel form-grid" onSubmit={onSubmit}>
          <h3>Novo animal</h3>
          <div className="two-columns">
            <div className="field">
              <label htmlFor="field_tag">Field tag</label>
              <input
                id="field_tag"
                value={form.field_tag}
                onChange={(event) => setForm((current) => ({ ...current, field_tag: event.target.value }))}
                required
              />
            </div>
            <div className="field">
              <label htmlFor="name">Nome</label>
              <input
                id="name"
                value={form.name}
                onChange={(event) => setForm((current) => ({ ...current, name: event.target.value }))}
              />
            </div>
            <div className="field">
              <label htmlFor="breed">Raça</label>
              <input
                id="breed"
                value={form.breed}
                onChange={(event) => setForm((current) => ({ ...current, breed: event.target.value }))}
              />
            </div>
            <div className="field">
              <label htmlFor="sex">Sexo</label>
              <input
                id="sex"
                value={form.sex}
                onChange={(event) => setForm((current) => ({ ...current, sex: event.target.value }))}
              />
            </div>
          </div>
          <button type="submit" disabled={mutation.isPending}>
            {mutation.isPending ? "Salvando..." : "Criar animal"}
          </button>
          {mutation.error ? <div className="empty-state">{mutation.error.message}</div> : null}
        </form>

        <article className="panel">
          <h3>Registro atual</h3>
          <QueryState
            isLoading={animalsQuery.isLoading}
            error={animalsQuery.error instanceof Error ? animalsQuery.error : null}
          />
          {animalsQuery.data && animalsQuery.data.length > 0 ? (
            <table className="table">
              <thead>
                <tr>
                  <th>Tag</th>
                  <th>Nome</th>
                  <th>Raça</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {animalsQuery.data.map((animal) => (
                  <tr key={animal.id}>
                    <td>{animal.field_tag}</td>
                    <td>{animal.name ?? "Sem nome"}</td>
                    <td>{animal.breed ?? "N/D"}</td>
                    <td>
                      <Badge value={animal.status} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : null}
          {animalsQuery.data && animalsQuery.data.length === 0 ? (
            <div className="empty-state">Nenhum animal cadastrado ainda.</div>
          ) : null}
        </article>
      </div>
    </section>
  );
}

