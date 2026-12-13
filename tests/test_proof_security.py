"""Security behavior tests for proof generation."""

from __future__ import annotations

import hashlib
import hmac
import json

import pytest

from app.proof import ProofEngine

KEY = "cruzx-test-signing-key-with-at-least-32-bytes"


def test_signing_key_is_required(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("CRUZX_SIGNING_KEY", raising=False)
    with pytest.raises(ValueError, match="CRUZX_SIGNING_KEY"):
        ProofEngine()


def test_rejects_weak_signing_key() -> None:
    with pytest.raises(ValueError, match="32 bytes"):
        ProofEngine(signing_key="short")


def test_signature_uses_hmac_sha256() -> None:
    engine = ProofEngine(signing_key=KEY)
    payload = {"change_id": "hmac-test", "tests_passed": True}
    proof = engine.generate(payload)
    signed = {key: value for key, value in proof.items() if key != "signature"}
    message = json.dumps(signed, sort_keys=True, separators=(",", ":")).encode("utf-8")
    expected = hmac.new(KEY.encode("utf-8"), message, hashlib.sha256).hexdigest()
    assert proof["signature"] == expected


def test_proof_does_not_disclose_signing_key() -> None:
    proof = ProofEngine(signing_key=KEY).generate({"tests_passed": True})
    assert KEY not in repr(proof)
    assert "key_id" in proof
    assert "signed_by" not in proof


def test_missing_test_evidence_fails_closed() -> None:
    proof = ProofEngine(signing_key=KEY).generate({"change_id": "unknown-evidence"})
    assert proof["status"] == "failed"


def test_verify_rejects_signature_tampering() -> None:
    engine = ProofEngine(signing_key=KEY)
    payload = {"change_id": "verify", "tests_passed": True}
    proof = engine.generate(payload)
    proof["signature"] = "0" * 64
    assert engine.verify(proof, payload) is False


def test_verify_rejects_manifest_field_tampering() -> None:
    engine = ProofEngine(signing_key=KEY)
    payload = {"change_id": "verify", "tests_passed": False}
    proof = engine.generate(payload)
    proof["status"] = "verified"
    assert engine.verify(proof, payload) is False


def test_verify_rejects_malformed_fields() -> None:
    engine = ProofEngine(signing_key=KEY)
    payload = {"change_id": "verify", "tests_passed": True}
    proof = engine.generate(payload)
    proof["payload_sha256"] = "not-a-digest"
    proof["signature"] = "\ud800"
    assert engine.verify(proof, payload) is False
