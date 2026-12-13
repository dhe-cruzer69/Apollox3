"""Fail-closed authorization boundary for in-scope asset records."""

from dataclasses import dataclass
from datetime import UTC, datetime


class ScopeViolation(PermissionError):
    """Raised when an asset is not covered by an active scope grant."""


@dataclass(frozen=True, slots=True)
class ScopeGrant:
    grant_id: str
    asset_ids: frozenset[str]
    expires_at: datetime

    def __post_init__(self) -> None:
        if not self.grant_id.strip():
            raise ValueError("grant_id must not be empty")
        if not self.asset_ids or any(not asset_id.strip() for asset_id in self.asset_ids):
            raise ValueError("asset_ids must contain non-empty identifiers")
        if self.expires_at.tzinfo is None or self.expires_at.utcoffset() is None:
            raise ValueError("expires_at must include a timezone")

    def require_authorized(
        self, asset_id: str, *, at: datetime | None = None
    ) -> None:
        checked_at = at or datetime.now(UTC)
        if checked_at.tzinfo is None or checked_at.utcoffset() is None:
            raise ValueError("authorization time must include a timezone")
        if checked_at >= self.expires_at:
            raise ScopeViolation("scope grant has expired")
        if asset_id not in self.asset_ids:
            raise ScopeViolation("asset is not included in the scope grant")
