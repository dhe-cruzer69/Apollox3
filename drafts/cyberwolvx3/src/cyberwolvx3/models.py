"""Small immutable records for normalized defensive findings."""

from dataclasses import dataclass
from datetime import datetime
from enum import StrEnum


class Severity(StrEnum):
    INFO = "info"
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


@dataclass(frozen=True, slots=True)
class Asset:
    asset_id: str
    display_name: str
    source: str

    def __post_init__(self) -> None:
        for field_name in ("asset_id", "display_name", "source"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} must not be empty")


@dataclass(frozen=True, slots=True)
class Finding:
    finding_id: str
    asset_id: str
    title: str
    severity: Severity
    source: str
    observed_at: datetime

    def __post_init__(self) -> None:
        for field_name in ("finding_id", "asset_id", "title", "source"):
            if not getattr(self, field_name).strip():
                raise ValueError(f"{field_name} must not be empty")
        if self.observed_at.tzinfo is None or self.observed_at.utcoffset() is None:
            raise ValueError("observed_at must include a timezone")
