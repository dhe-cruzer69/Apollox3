"""HTTP contract tests for the optional proofforge server."""

from typing import Any

import pytest
from fastapi.testclient import TestClient

import app.main as main_module
from app.main import app
from app.proof import ProofEngine

TEST_KEY = "cruzx-test-signing-key-with-at-least-32-bytes"


@pytest.fixture(autouse=True)
def configure_signing_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("CRUZX_SIGNING_KEY", TEST_KEY)
    main_module.engine = ProofEngine(signing_key=TEST_KEY)


def _client() -> TestClient:
    return TestClient(app)


def test_health_reports_service_identity() -> None:
    response = _client().get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "service": "cruzx-proofforge"}


def test_create_proof_returns_signed_artifact() -> None:
    payload: dict[str, Any] = {
        "change_id": "http-1",
        "tests_passed": True,
        "checks": ["unit"],
    }

    response = _client().post("/proof", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "verified"
    assert body["payload_sha256"]
    assert body["signature"]
    assert body["version"]

    # The artifact must actually verify against the payload that produced it.
    assert main_module.engine is not None
    assert main_module.engine.verify(body, payload) is True


def test_signed_artifact_does_not_verify_for_tampered_payload() -> None:
    payload: dict[str, Any] = {
        "change_id": "http-2",
        "tests_passed": True,
        "checks": ["unit"],
    }

    body = _client().post("/proof", json=payload).json()

    tampered = {**payload, "tests_passed": False}
    assert main_module.engine is not None
    assert main_module.engine.verify(body, tampered) is False


def test_create_proof_rejects_non_object_body() -> None:
    response = _client().post("/proof", json=["not", "an", "object"])

    assert response.status_code == 422
