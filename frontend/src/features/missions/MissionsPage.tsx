import { FormEvent, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useAuth } from "../../app/auth";
import { Badge } from "../../components/Badge";
import { QueryState } from "../../components/QueryState";
import { createMission, listMissions, listSessions } from "../../lib/api";

export function MissionsPage() {
  const queryClient = useQueryClient();
  const { role } = useAuth();
  const [form, setForm] = useState({
    session_id: "",
    platform_name: "",
    sensor_name: "",
    gimbal_mode: "",
    altitude_agl_m: 25,
    velocity_mps: 3,
    fps: 30,
    resolution_width: 1920,
    resolution_height: 1080,
  });

  const sessionsQuery = useQuery({
    queryKey: ["sessions", role],
    queryFn: () => listSessions(role),
  });
  const missionsQuery = useQuery({
    queryKey: ["missions", role],
    queryFn: () => listMissions(role),
  });

  const mutation = useMutation({
    mutationFn: () =>
      createMission(role, {
        ...form,
        sensor_name: form.sensor_name || undefined,
        gimbal_mode: form.gimbal_mode || undefined,
      }),
    onSuccess: async () => {
      await queryClient.invalidateQueries({ queryKey: ["missions"] });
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
          <h2>Missions</h2>
          <p>Metadados mínimos definem se a missão fica pronta ou pendente para revisão científica.</p>
        </div>
      </header>

      <div className="panel-grid">
        <form className="panel form-grid" onSubmit={onSubmit}>
          <h3>Nova missão</h3>
          <div className="field">
            <label htmlFor="session_id">Sessão</label>
            <select
              id="session_id"
              value={form.session_id}
              onChange={(event) => setForm((current) => ({ ...current, session_id: event.target.value }))}
              required
            >
              <option value="">Selecione</option>
              {sessionsQuery.data?.map((session) => (
                <option key={session.id} value={session.id}>
                  {session.label}
                </option>
              ))}
            </select>
          </div>
          <div className="two-columns">
            <div className="field">
              <label htmlFor="platform_name">Plataforma</label>
              <input
                id="platform_name"
                value={form.platform_name}
                onChange={(event) => setForm((current) => ({ ...current, platform_name: event.target.value }))}
                required
              />
            </div>
            <div className="field">
              <label htmlFor="sensor_name">Sensor</label>
              <input
                id="sensor_name"
                value={form.sensor_name}
                onChange={(event) => setForm((current) => ({ ...current, sensor_name: event.target.value }))}
              />
            </div>
            <div className="field">
              <label htmlFor="gimbal_mode">Gimbal mode</label>
              <input
                id="gimbal_mode"
                value={form.gimbal_mode}
                onChange={(event) => setForm((current) => ({ ...current, gimbal_mode: event.target.value }))}
              />
            </div>
            <div className="field">
              <label htmlFor="altitude_agl_m">Altitude AGL (m)</label>
              <input
                id="altitude_agl_m"
                type="number"
                value={form.altitude_agl_m}
                onChange={(event) =>
                  setForm((current) => ({ ...current, altitude_agl_m: Number(event.target.value) }))
                }
              />
            </div>
            <div className="field">
              <label htmlFor="velocity_mps">Velocidade (m/s)</label>
              <input
                id="velocity_mps"
                type="number"
                step="0.1"
                value={form.velocity_mps}
                onChange={(event) =>
                  setForm((current) => ({ ...current, velocity_mps: Number(event.target.value) }))
                }
              />
            </div>
            <div className="field">
              <label htmlFor="fps">FPS</label>
              <input
                id="fps"
                type="number"
                value={form.fps}
                onChange={(event) => setForm((current) => ({ ...current, fps: Number(event.target.value) }))}
              />
            </div>
            <div className="field">
              <label htmlFor="resolution_width">Largura</label>
              <input
                id="resolution_width"
                type="number"
                value={form.resolution_width}
                onChange={(event) =>
                  setForm((current) => ({ ...current, resolution_width: Number(event.target.value) }))
                }
              />
            </div>
            <div className="field">
              <label htmlFor="resolution_height">Altura</label>
              <input
                id="resolution_height"
                type="number"
                value={form.resolution_height}
                onChange={(event) =>
                  setForm((current) => ({ ...current, resolution_height: Number(event.target.value) }))
                }
              />
            </div>
          </div>
          <button type="submit" disabled={mutation.isPending || sessionsQuery.data?.length === 0}>
            {mutation.isPending ? "Salvando..." : "Criar missão"}
          </button>
        </form>

        <article className="panel">
          <h3>Missões de voo</h3>
          <QueryState
            isLoading={missionsQuery.isLoading || sessionsQuery.isLoading}
            error={
              missionsQuery.error instanceof Error
                ? missionsQuery.error
                : sessionsQuery.error instanceof Error
                  ? sessionsQuery.error
                  : null
            }
          />
          {missionsQuery.data && missionsQuery.data.length > 0 ? (
            <table className="table">
              <thead>
                <tr>
                  <th>Plataforma</th>
                  <th>Sensor</th>
                  <th>Regime</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {missionsQuery.data.map((mission) => (
                  <tr key={mission.id}>
                    <td>{mission.platform_name}</td>
                    <td>{mission.sensor_name ?? "Pendente"}</td>
                    <td>
                      {mission.altitude_agl_m} m / {mission.velocity_mps} m/s / {mission.fps} fps
                    </td>
                    <td>
                      <Badge value={mission.status} />
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : null}
          {missionsQuery.data && missionsQuery.data.length === 0 ? (
            <div className="empty-state">Nenhuma missão criada ainda.</div>
          ) : null}
        </article>
      </div>
    </section>
  );
}

