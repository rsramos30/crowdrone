import type { Animal, Mission, SessionRecord, VideoAsset } from "./types";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000/api/v1";

type RequestOptions = {
  method?: string;
  role: string;
  body?: BodyInit | null;
  headers?: Record<string, string>;
};

async function request<T>(path: string, options: RequestOptions): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    method: options.method ?? "GET",
    headers: {
      "X-Role": options.role,
      "X-User": "scientist-ui",
      ...options.headers,
    },
    body: options.body ?? null,
  });

  if (!response.ok) {
    const payload = await response.json().catch(() => ({ detail: "Unknown API error" }));
    throw new Error(payload.detail ?? "Unknown API error");
  }

  return response.json() as Promise<T>;
}

export function listAnimals(role: string) {
  return request<Animal[]>("/animals", { role });
}

export function createAnimal(role: string, payload: Partial<Animal> & { field_tag: string }) {
  return request<Animal>("/animals", {
    method: "POST",
    role,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function listSessions(role: string) {
  return request<SessionRecord[]>("/sessions", { role });
}

export function createSession(
  role: string,
  payload: {
    label: string;
    date_start: string;
    date_end?: string;
    location?: string;
    lighting_condition?: string;
  },
) {
  return request<SessionRecord>("/sessions", {
    method: "POST",
    role,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function listMissions(role: string) {
  return request<Mission[]>("/missions", { role });
}

export function createMission(
  role: string,
  payload: {
    session_id: string;
    platform_name: string;
    sensor_name?: string;
    gimbal_mode?: string;
    altitude_agl_m: number;
    velocity_mps: number;
    fps: number;
    resolution_width: number;
    resolution_height: number;
  },
) {
  return request<Mission>("/missions", {
    method: "POST",
    role,
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export function listAssets(role: string) {
  return request<VideoAsset[]>("/assets", { role });
}

export function uploadAsset(role: string, payload: { flightMissionId: string; file: File }) {
  const formData = new FormData();
  formData.append("flight_mission_id", payload.flightMissionId);
  formData.append("file", payload.file);

  return request<VideoAsset>("/assets/upload", {
    method: "POST",
    role,
    body: formData,
  });
}
