from __future__ import annotations

from dataclasses import dataclass

from src.core.exceptions import AppError


@dataclass(slots=True)
class GroundTruthValidationResult:
    is_valid: bool
    errors: list[str]


def validate_ground_truth_window(time_start_ms: int, time_end_ms: int) -> GroundTruthValidationResult:
    errors: list[str] = []
    if time_start_ms < 0:
        errors.append("time_start_ms must be non-negative.")
    if time_end_ms <= time_start_ms:
        errors.append("time_end_ms must be greater than time_start_ms.")
    return GroundTruthValidationResult(is_valid=not errors, errors=errors)


def ensure_ground_truth_window(time_start_ms: int, time_end_ms: int) -> None:
    result = validate_ground_truth_window(time_start_ms=time_start_ms, time_end_ms=time_end_ms)
    if not result.is_valid:
        raise AppError("; ".join(result.errors), status_code=422)

