#!/usr/bin/env python3
"""Local consistency check for the HMAC proof format."""

from __future__ import annotations

import json
import secrets
import sys
from pathlib import Path

# Ensure package is importable
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.proof import ProofEngine


def main() -> int:
    engine = ProofEngine(signing_key=secrets.token_hex(32))
    sample_payload = {
        "change_id": "demo-ai-patch-001",
        "files": ["src/example.py"],
        "tests_passed": True,
        "checks": ["unit", "integration"],
        "policy": {
            "required_checks": ["unit", "integration"],
            "fail_on_regression": True,
            "max_allowed_coverage_drop": 2,
        },
    }

    proof = engine.generate(sample_payload)

    # The artifact demonstrates the format only; its key is intentionally ephemeral.
    out = Path("proof.json")
    out.write_text(json.dumps(proof, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote demo artifact {out}; no independent verification key is retained")

    # Verify
    if not engine.verify(proof, sample_payload):
        print("FAIL: proof verification failed")
        return 1

    # Required fields check
    required = ["version", "timestamp", "payload_sha256", "signature", "status"]
    missing = [k for k in required if k not in proof]
    if missing:
        print(f"FAIL: missing fields {missing}")
        return 1

    if proof["status"] != "verified":
        print("FAIL: status is not verified")
        return 1

    print("Local format check passed — proof generated, signed, and verified in-process")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
