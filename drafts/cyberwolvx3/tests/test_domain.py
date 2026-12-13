from datetime import UTC, datetime, timedelta

import pytest
from cyberwolvx3.models import Asset, Finding, Severity
from cyberwolvx3.scope import ScopeGrant, ScopeViolation


def test_scope_grant_allows_only_listed_assets_before_expiry() -> None:
    now = datetime.now(UTC)
    grant = ScopeGrant(
        grant_id="review-1",
        asset_ids=frozenset({"asset-1"}),
        expires_at=now + timedelta(minutes=5),
    )

    grant.require_authorized("asset-1", at=now)

    with pytest.raises(ScopeViolation, match="not included"):
        grant.require_authorized("asset-2", at=now)


def test_scope_grant_rejects_expiry_boundary() -> None:
    expires_at = datetime.now(UTC)
    grant = ScopeGrant(
        grant_id="review-1",
        asset_ids=frozenset({"asset-1"}),
        expires_at=expires_at,
    )

    with pytest.raises(ScopeViolation, match="expired"):
        grant.require_authorized("asset-1", at=expires_at)


def test_scope_grant_rejects_naive_timestamps() -> None:
    with pytest.raises(ValueError, match="timezone"):
        ScopeGrant(
            grant_id="review-1",
            asset_ids=frozenset({"asset-1"}),
            expires_at=datetime(2030, 1, 1),
        )


def test_normalized_records_require_identity_and_timezone() -> None:
    with pytest.raises(ValueError, match="asset_id"):
        Asset(asset_id=" ", display_name="host", source="fixture")

    with pytest.raises(ValueError, match="timezone"):
        Finding(
            finding_id="finding-1",
            asset_id="asset-1",
            title="Example",
            severity=Severity.LOW,
            source="fixture",
            observed_at=datetime(2030, 1, 1),
        )
