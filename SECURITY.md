# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |

## Reporting a Vulnerability

Please report security issues privately.

- Preferred: open a private GitHub security advisory on this repository
- Or email the maintainers (see profile)

**Response SLA**: acknowledgment within 48 hours. We aim to provide a fix or mitigation timeline within 7 days for confirmed high/critical issues.

## Implemented Controls

- CI rejects Ruff, mypy, pytest coverage, secret, dependency, Bandit, and acceptance failures.
- Third-party GitHub Actions in the current CI workflow are pinned to immutable commit SHAs.
- Checkout sets `persist-credentials: false`.
- The proof engine requires a signing key of at least 32 UTF-8 bytes and fails verification on tampered manifests.
- Secrets must be supplied through local environment variables or GitHub Actions secrets, never source files.

## Planned, Not Implemented

- Keyless cosign signing.
- CycloneDX SBOM generation.
- GitHub artifact attestation verification for an end-to-end release gate.
- Independent proof-of-test evidence or a durable provenance service.

Do not represent the current HMAC manifest or uploaded package distributions as independently verified provenance. These capabilities are documented planning targets, not completed controls.

## HMAC Trust Boundary

The HMAC signature protects a manifest against modification only when the signing key remains confidential and the caller supplies genuine evidence. It does not prove that tests ran, that a build occurred in GitHub Actions, or that source is safe.

The API's `tests_passed` field is caller-controlled. Production authorization, durable key management, rate limiting, and evidence-source authentication are not implemented.

## Threat Model

Threats addressed in the current code include weak or missing local signing keys and manifest or payload tampering. Known limitations include caller-controlled evidence, shared or predictable development keys, unauthenticated local HTTP proof creation, and no revocation or key rotation mechanism.
