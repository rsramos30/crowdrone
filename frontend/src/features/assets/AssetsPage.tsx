import { FormEvent, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { useAuth } from "../../app/auth";
import { Badge } from "../../components/Badge";
import { QueryState } from "../../components/QueryState";
import { listAssets, listMissions, uploadAsset } from "../../lib/api";

export function AssetsPage() {
  const queryClient = useQueryClient();
  const { role } = useAuth();
  const [flightMissionId, setFlightMissionId] = useState("");
  const [file, setFile] = useState<File | null>(null);

  const missionsQuery = useQuery({
    queryKey: ["missions", role],
    queryFn: () => listMissions(role),
  });
  const assetsQuery = useQuery({
    queryKey: ["assets", role],
    queryFn: () => listAssets(role),
  });

  const mutation = useMutation({
    mutationFn: () => {
      if (!file) {
        throw new Error("Selecione um arquivo antes do upload.");
      }
      return uploadAsset(role, { flightMissionId, file });
    },
    onSuccess: async () => {
      setFile(null);
      await queryClient.invalidateQueries({ queryKey: ["assets"] });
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
          <h2>Assets</h2>
          <p>Uploads ficam rastreados por missão e já herdam o status de completude científica.</p>
        </div>
      </header>

      <div className="panel-grid">
        <form className="panel form-grid" onSubmit={onSubmit}>
          <h3>Upload de vídeo</h3>
          <div className="field">
            <label htmlFor="flightMissionId">Missão</label>
            <select
              id="flightMissionId"
              value={flightMissionId}
              onChange={(event) => setFlightMissionId(event.target.value)}
              required
            >
              <option value="">Selecione</option>
              {missionsQuery.data?.map((mission) => (
                <option key={mission.id} value={mission.id}>
                  {mission.platform_name} ({mission.status})
                </option>
              ))}
            </select>
          </div>
          <div className="field">
            <label htmlFor="asset_file">Arquivo</label>
            <input
              id="asset_file"
              type="file"
              accept="video/*"
              onChange={(event) => setFile(event.target.files?.[0] ?? null)}
              required
            />
          </div>
          <button type="submit" disabled={mutation.isPending || !flightMissionId || !file}>
            {mutation.isPending ? "Enviando..." : "Enviar ativo"}
          </button>
          {mutation.error ? <div className="empty-state">{mutation.error.message}</div> : null}
        </form>

        <article className="panel">
          <h3>Ativos registrados</h3>
          <QueryState
            isLoading={assetsQuery.isLoading || missionsQuery.isLoading}
            error={
              assetsQuery.error instanceof Error
                ? assetsQuery.error
                : missionsQuery.error instanceof Error
                  ? missionsQuery.error
                  : null
            }
          />
          {assetsQuery.data && assetsQuery.data.length > 0 ? (
            <table className="table">
              <thead>
                <tr>
                  <th>Mission ID</th>
                  <th>Ingestão</th>
                  <th>Metadata</th>
                  <th>Checksum</th>
                </tr>
              </thead>
              <tbody>
                {assetsQuery.data.map((asset) => (
                  <tr key={asset.id}>
                    <td>{asset.flight_mission_id}</td>
                    <td>
                      <Badge value={asset.ingestion_status} />
                    </td>
                    <td>
                      <Badge value={asset.metadata_status} />
                    </td>
                    <td>{asset.checksum.slice(0, 12)}...</td>
                  </tr>
                ))}
              </tbody>
            </table>
          ) : null}
          {assetsQuery.data && assetsQuery.data.length === 0 ? (
            <div className="empty-state">Nenhum ativo enviado ainda.</div>
          ) : null}
        </article>
      </div>
    </section>
  );
}

