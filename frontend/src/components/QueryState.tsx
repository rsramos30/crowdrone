export function QueryState({
  isLoading,
  error,
}: {
  isLoading: boolean;
  error: Error | null;
}) {
  if (isLoading) {
    return <div className="empty-state">Carregando dados...</div>;
  }

  if (error) {
    return <div className="empty-state">Falha ao carregar: {error.message}</div>;
  }

  return null;
}
