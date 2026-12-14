# Architecture

## Scope

This repository contains a Python proof-manifest prototype and an optional FastAPI surface. It is not currently a hosted provenance system.

## Component diagram

```mermaid
flowchart TB
    Client[Caller or HTTP client]
    API[FastAPI application]
    Engine[ProofEngine]
    Payload[Canonical JSON payload]
    Digest[SHA-256 payload digest]
    HMAC[HMAC-SHA256 manifest signature]
    Verification[Local manifest verification]
    Key[CRUZX_SIGNING_KEY]

    Client -->|change evidence JSON| API
    API --> Engine
    Key --> Engine
    Engine --> Payload
    Payload --> Digest
    Payload --> HMAC
    HMAC --> Verification
    Digest --> Verification
```

## Responsibilities

### ProofEngine

`app/proof.py`:

- Loads a signing key from an explicit argument or `CRUZX_SIGNING_KEY`.
- Rejects missing keys and keys shorter than 32 UTF-8 bytes.
- Canonically serializes caller payload JSON.
- Computes a SHA-256 digest and HMAC-SHA256 signature.
- Derives a short, non-secret key identifier.
- Verifies the payload digest, key identifier, and manifest signature.

### FastAPI application

`app/main.py` exposes:

- `GET /health`: service identity and basic availability.
- `POST /proof`: proof generation with a configured key.

The endpoint does not authenticate callers, enforce per-client authorization, persist keys, or attest evidence sources.

### Policy data

`policies/default.yaml` is example policy data. It is not currently enforced by `ProofEngine` or the FastAPI endpoint.

### CI

The GitHub Actions workflow:

- Checks out the repository without persisted credentials.
- Installs the locked uv environment.
- Runs Ruff, mypy, pytest, Gitleaks, pip-audit, Bandit, and acceptance format checks.
- Builds an sdist and wheel and uploads the distributions as ordinary workflow artifacts.
- Builds and smoke-tests the Docker image on pull requests. A `v*` tag publishes a Linux/amd64 image to GHCR with version and commit-SHA tags.

The container workflow does not deploy to a runtime host or currently generate a verified build attestation or CycloneDX SBOM.

## Evidence lifecycle

1. A caller supplies JSON.
2. The engine canonicalizes the JSON and computes SHA-256.
3. The engine signs the manifest fields with HMAC-SHA256.
4. Local verification compares the original payload digest, key identifier, and signature.
5. A consumer can inspect status and fields, but should not interpret the result as external provenance.

The engine cannot establish whether `tests_passed: true` came from a test runner, whether the payload describes the deployed source, or whether the underlying source is safe.

## Trust boundaries

| Boundary | Trusted by current implementation | Known weakness |
|---|---|---|
| Signing key | Process environment or explicit constructor | No key service, rotation, or revocation |
| Caller payload | Caller-controlled JSON | Evidence fields are not authenticated |
| Local process | Python runtime and same-process verification | No hardware root or external verifier |
| GitHub Actions | Workflow checkout, runner, and actions | CI status is not linked to a signed proof decision |
| Distribution artifact | Locally built files | Upload proves only runner packaging, not provenance |
| Policy | YAML example only | No runtime policy enforcement |

## Release data flow target

The intended future architecture is documented in [portfolio/apollox3-project-plan.md](portfolio/apollox3-project-plan.md). It requires a real package build, platform attestation, a constrained verifier, strict policy, and an explicit decision report. Until implemented, do not describe the current prototype as satisfying that architecture.
