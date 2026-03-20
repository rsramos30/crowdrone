from enum import StrEnum


class AnimalStatus(StrEnum):
    active = "active"
    inactive = "inactive"


class MissionStatus(StrEnum):
    metadata_pending = "metadata_pending"
    ready = "ready"


class IngestionStatus(StrEnum):
    uploaded = "uploaded"
    validated = "validated"
    ready = "ready"
    processing = "processing"
    processed = "processed"
    failed = "failed"


class MetadataStatus(StrEnum):
    complete = "complete"
    pending_review = "pending_review"


class GroundTruthSourceType(StrEnum):
    manual = "manual"
    imported = "imported"
    validated = "validated"

