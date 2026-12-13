"""Core proof generation and signing logic."""

from __future__ import annotations

import hashlib
import hmac
import json
import os
from datetime import UTC, datetime
from typing import Any

MIN_SIGNING_KEY_BYTES = 32


class ProofEngine:
    """Generate keyed proof manifests for caller-supplied change evidence."""

    def __init__(self, signing_key: str | None = None) -> None:
        key = signing_key if signing_key is not None else os.getenv("CRUZX_SIGNING_KEY")
        if not isinstance(key, str) or not key:
            raise ValueError("CRUZX_SIGNING_KEY or an explicit signing_key is required")
        key_bytes = key.encode("utf-8")
        if len(key_bytes) < MIN_SIGNING_KEY_BYTES:
            raise ValueError("signing key must contain at least 32 bytes")
        self._signing_key = key_bytes
        self._key_id = hashlib.sha256(key_bytes).hexdigest()[:16]

    def generate(self, payload: dict[str, Any]) -> dict[str, Any]:
        """Create a proof artifact from a change description."""
        content = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
        digest = hashlib.sha256(content).hexdigest()
        proof = {
            "version": "1.1",
            "timestamp": datetime.now(UTC).isoformat(),
            "payload_sha256": digest,
            "key_id": self._key_id,
            "checks": payload.get("checks", []),
            "status": "verified" if payload.get("tests_passed") is True else "failed",
            "policy": payload.get("policy", {}),
        }
        proof["signature"] = self._sign(proof)
        return proof

    def _sign(self, manifest: dict[str, Any]) -> str:
        """Sign the canonical manifest excluding the signature field."""
        signed_manifest = {key: value for key, value in manifest.items() if key != "signature"}
        content = json.dumps(
            signed_manifest,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        return hmac.new(self._signing_key, content, hashlib.sha256).hexdigest()

    def verify(self, proof: dict[str, Any], original_payload: dict[str, Any]) -> bool:
        """Verify a proof against the original payload."""
        try:
            content = json.dumps(
                original_payload,
                sort_keys=True,
                separators=(",", ":"),
                ensure_ascii=True,
            ).encode("ascii")
            expected_digest = hashlib.sha256(content).hexdigest()
            payload_digest = str(proof.get("payload_sha256", ""))
            signature = str(proof.get("signature", ""))
            if not hmac.compare_digest(payload_digest, expected_digest):
                return False
            if not hmac.compare_digest(str(proof.get("key_id", "")), self._key_id):
                return False
            expected_signature = self._sign(proof)
            return hmac.compare_digest(signature, expected_signature)
        except (TypeError, ValueError, UnicodeEncodeError):
            return False
