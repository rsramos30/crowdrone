export type Animal = {
  id: string;
  field_tag: string;
  name?: string | null;
  breed?: string | null;
  sex?: string | null;
  status: string;
};

export type SessionRecord = {
  id: string;
  label: string;
  date_start: string;
  date_end?: string | null;
  location?: string | null;
  lighting_condition?: string | null;
};

export type Mission = {
  id: string;
  session_id: string;
  platform_name: string;
  sensor_name?: string | null;
  gimbal_mode?: string | null;
  altitude_agl_m: number;
  velocity_mps: number;
  fps: number;
  resolution_width: number;
  resolution_height: number;
  status: string;
};

export type VideoAsset = {
  id: string;
  flight_mission_id: string;
  ingestion_status: string;
  metadata_status: string;
  checksum: string;
  duration_ms?: number | null;
};

