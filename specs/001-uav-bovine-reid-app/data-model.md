# Data Model — UAV Bovine Re-ID Research App

## Overview

O domínio foi desenhado para suportar:
1. captura e contexto experimental,
2. pipeline de visão computacional,
3. retrieval e decisão open-set,
4. comparação experimental e exportação científica.

## Entities

### Animal
- `id`
- `field_tag`
- `name` (optional)
- `sex` (optional)
- `breed` (optional)
- `status` (`active`, `inactive`)
- `notes`
- timestamps

**Relationships**
- has many `GroundTruthObservation`
- has many `EmbeddingVector` via approved enrollment
- has many `IdentityDecision` as predicted/ground-truth target

---

### Session
- `id`
- `label`
- `date_start`
- `date_end`
- `location`
- `lighting_condition`
- `notes`
- timestamps

**Relationships**
- has many `FlightMission`
- has many `Animal` through participation context
- has many `ExperimentRun`

---

### FlightMission
- `id`
- `session_id`
- `platform_name`
- `sensor_name`
- `lens_info`
- `gimbal_mode`
- `altitude_agl_m`
- `velocity_mps`
- `fps`
- `resolution_width`
- `resolution_height`
- `shutter_info` (optional)
- `compression_profile` (optional)
- `status`
- timestamps

**Relationships**
- belongs to `Session`
- has many `VideoAsset`
- has many `ProcessingRun`

---

### VideoAsset
- `id`
- `flight_mission_id`
- `storage_uri`
- `checksum`
- `duration_ms`
- `size_bytes`
- `ingestion_status`
- `metadata_status`
- `captured_at`
- timestamps

**Relationships**
- belongs to `FlightMission`
- has many `ProcessingRun`

---

### GroundTruthObservation
- `id`
- `animal_id`
- `session_id`
- `flight_mission_id` (optional)
- `source_type` (`manual`, `imported`, `validated`)
- `time_start_ms`
- `time_end_ms`
- `confidence`
- `validated_by`
- `notes`
- timestamps

**Relationships**
- belongs to `Animal`
- belongs to `Session`
- optionally belongs to `FlightMission`

---

### ProcessingRun
- `id`
- `video_asset_id`
- `pipeline_config`
- `encoder_version_id` (optional)
- `status`
- `started_at`
- `finished_at`
- `resume_token` (optional)
- `is_official`
- `failure_reason` (optional)
- timestamps

**Relationships**
- belongs to `VideoAsset`
- has many `Detection`
- has many `Tracklet`
- has many `EmbeddingVector`

---

### Detection
- `id`
- `processing_run_id`
- `frame_index`
- `timestamp_ms`
- `bbox`
- `obb` (optional)
- `det_confidence`
- `occlusion_score` (optional)
- `raw_quality`
- timestamps

**Relationships**
- belongs to `ProcessingRun`
- may belong to `Tracklet`

---

### Tracklet
- `id`
- `processing_run_id`
- `track_number`
- `frame_start`
- `frame_end`
- `time_start_ms`
- `time_end_ms`
- `length_frames`
- `status`
- timestamps

**Relationships**
- belongs to `ProcessingRun`
- has many `CropEvidence`
- has one aggregated embedding representation (derived)
- has many `IdentityQuery`

---

### CropEvidence
- `id`
- `tracklet_id`
- `detection_id`
- `crop_uri`
- `crop_type` (`obb`, `bbox`)
- `theta`
- `blur_score`
- `visibility_score`
- `quality_score`
- `eligible` (bool)
- `eligibility_reason`
- timestamps

**Relationships**
- belongs to `Tracklet`
- belongs to `Detection`
- has zero or many `EmbeddingVector`

---

### EncoderVersion
- `id`
- `name`
- `mode` (`frozen`, `domain_adapted`)
- `framework`
- `embedding_dim`
- `model_checksum`
- `preprocessing_config`
- `status` (`draft`, `validated`, `active`, `archived`)
- timestamps

**Relationships**
- has many `EmbeddingVector`
- has many `ProcessingRun`
- has many `GallerySnapshot`

---

### EmbeddingVector
- `id`
- `crop_evidence_id`
- `encoder_version_id`
- `vector_uri` or inline serialized reference
- `norm_l2`
- `is_enrollment_candidate`
- `enrollment_status` (`candidate`, `approved`, `rejected`)
- `quality_weight`
- timestamps

**Relationships**
- belongs to `CropEvidence`
- belongs to `EncoderVersion`

---

### GallerySnapshot
- `id`
- `label`
- `encoder_version_id`
- `selection_manifest_uri`
- `status` (`draft`, `built`, `published`, `archived`)
- `notes`
- timestamps

**Relationships**
- belongs to `EncoderVersion`
- has one `VectorIndexSnapshot`

---

### VectorIndexSnapshot
- `id`
- `gallery_snapshot_id`
- `backend_type` (`faiss`)
- `artifact_uri`
- `checksum`
- `build_config`
- `status`
- timestamps

**Relationships**
- belongs to `GallerySnapshot`
- has many `IdentityQuery`

---

### IdentityQuery
- `id`
- `tracklet_id`
- `vector_index_snapshot_id`
- `k_neighbors`
- `status`
- `requested_by`
- timestamps

**Relationships**
- belongs to `Tracklet`
- belongs to `VectorIndexSnapshot`
- has one `IdentityDecision`

---

### IdentityDecision
- `id`
- `identity_query_id`
- `predicted_animal_id` (nullable)
- `decision_label` (`accepted`, `unknown`, `inconclusive`)
- `best_score`
- `second_score`
- `margin_score`
- `threshold_id`
- `reason_code`
- `evidence_manifest_uri`
- timestamps

**Relationships**
- belongs to `IdentityQuery`
- optionally belongs to `Animal`

---

### SpatialBinMetric
- `id`
- `experiment_run_id`
- `flight_mission_id`
- `bin_label`
- `bin_start`
- `bin_end`
- `mu_intra`
- `mu_inter`
- `phi`
- `rank1`
- `map`
- `var_temp`
- timestamps

**Relationships**
- belongs to `ExperimentRun`
- belongs to `FlightMission`

---

### ExperimentRun
- `id`
- `session_id`
- `label`
- `dataset_manifest_uri`
- `comparison_config`
- `status`
- `started_at`
- `finished_at`
- `export_bundle_id` (nullable)
- timestamps

**Relationships**
- belongs to `Session`
- has many `SpatialBinMetric`
- has many metric aggregates
- optionally has one `ExportBundle`

---

### ExportBundle
- `id`
- `experiment_run_id`
- `storage_uri`
- `manifest_uri`
- `checksum`
- `exported_at`
- timestamps

**Relationships**
- belongs to `ExperimentRun`

## Derived/Computed Concepts

### Aggregated Tracklet Embedding
Não é entidade autônoma obrigatória na primeira versão. Pode ser view materializada ou artefato derivado:
- weighted mean over eligible frame embeddings
- normalized result
- linked to threshold configuration and encoder version

### Flight-Quality Metrics
Podem ser armazenadas em tabela própria posterior, mas ao menos precisam ser persistidas por missão/configuração:
- observed GSD
- body pixel length/width
- average blur
- eligible frame count
- temporal stability indicators

## Invariants

- Um `EmbeddingVector` nunca pode existir sem `EncoderVersion`.
- Uma `IdentityDecision` nunca pode existir sem `IdentityQuery`.
- Um `VectorIndexSnapshot` só pode ser publicado se o `GallerySnapshot` correspondente estiver built.
- Um `ProcessingRun` oficial exige metadados obrigatórios completos no `VideoAsset`/`FlightMission`.
- Não pode haver consulta contra índice incompatível com o encoder esperado do tracklet agregado.
