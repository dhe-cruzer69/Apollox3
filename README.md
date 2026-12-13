# CruzX ProofForge

![Apollox3 ProofForge project logo](docs/assets/apollox3-logo.svg)

[![CI](https://github.com/dhe-cruzer69/Apollox3/actions/workflows/ci.yml/badge.svg)](https://github.com/dhe-cruzer69/Apollox3/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

CruzX ProofForge is an early Python prototype for producing HMAC-signed proof manifests for caller-supplied change evidence. It is also the implementation checkout for the broader Apollox3 portfolio plan.

**Current status:** prototype, not production-ready, and not an independent provenance service. The repository does not yet provide a verified release attestation or prove that tests ran.

## What it does

- Computes a SHA-256 digest of the supplied JSON payload.
- Requires a local signing key of at least 32 bytes.
- Creates an HMAC-SHA256 signature over the canonical manifest.
- Exposes a small FastAPI health and proof endpoint.
- Runs format, unit, HTTP, security, dependency, and coverage checks in CI.
- Builds source and wheel distributions for downloaded GitHub Actions artifacts.
- Builds and smoke-tests a non-root container; version tags publish the image to GHCR.

The proof engine is useful for local integrity experiments and tamper-detection tests. It is not a substitute for a build attestation, Sigstore signature, or independent test system.

## Architecture

```mermaid
flowchart LR
    Caller[Caller or local client] -->|JSON change payload| API[FastAPI proof endpoint]
    API --> Engine[ProofEngine]
    Engine --> Digest[SHA-256 payload digest]
    Engine --> HMAC[HMAC-SHA256 signature]
    HMAC --> Manifest[Locally signed proof manifest]
    Manifest --> Verify[Local verification]

    subgraph Evidence boundaries
        Caller
        Digest
        HMAC
        Verify
    end

    CI[GitHub Actions CI] --> Checks[Ruff, mypy, pytest, gitleaks, pip-audit, Bandit]
    CI --> Package[sdist and wheel build]
    Package --> Artifact[Uploaded distribution artifact]
```

The architecture and trust boundaries are described in [docs/architecture.md](docs/architecture.md).

## Evidence boundaries

| Capability | Implemented | Evidence it provides | Important limitation |
|---|---:|---|---|
| SHA-256 payload digest | Yes | Detects digest mismatch for the original payload | Caller supplies the payload |
| HMAC-SHA256 manifest | Yes | Integrity under a confidential signing key | Does not prove external evidence is true |
| Weak-key rejection | Yes | Rejects missing or short keys | Key storage and rotation are not implemented |
| FastAPI proof endpoint | Yes | Local HTTP proof generation | No authentication or authorization |
| Unit and HTTP tests | Yes | Exercises implemented engine and API behavior | CI result is not independent provenance |
| Ruff, mypy, Bandit | Yes | Code-quality and static-analysis findings | Static checks do not prove runtime safety |
| Dependency and secret scans | Yes | Reports detectable risks | Findings and coverage are not a security guarantee |
| Python package build | Yes | Produces an inspectable sdist and wheel | Upload is packaging, not signing |
| CycloneDX SBOM | No | N/A | Planned only |
| Cosign signing | No | N/A | Planned only |
| GitHub provenance verification | No | N/A | Planned only |

## Requirements

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- Git

## Install

```bash
git clone https://github.com/dhe-cruzer69/Apollox3.git
cd Apollox3
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e ".[dev]"
```

Using `uv` is the repository's primary workflow:

```bash
uv sync --frozen --all-extras
```

## Run the container

Build and run locally:

```bash
docker build -t apollox3:local .
docker run --rm --publish 127.0.0.1:8000:8000 apollox3:local
```

Check `http://127.0.0.1:8000/health`. The proof endpoint returns `503` until a signing key is supplied at runtime. Never bake the key into the image:

```bash
docker run --rm \
  --publish 127.0.0.1:8000:8000 \
  --env CRUZX_SIGNING_KEY \
  apollox3:local
```

Set `CRUZX_SIGNING_KEY` in the shell or inject it from your deployment platform's secret manager. The GitHub Actions workflow builds and smoke-tests containers on pull requests; pushing a `v*` tag publishes `ghcr.io/dhe-cruzer69/apollox3` with the version and commit-SHA tags. The first GHCR package may need its visibility changed manually in GitHub's package settings.

Publishing a container image is not a live service deployment. No hosting provider is configured in this repository yet.

## Configure signing

Generate a random key for each development environment:

```bash
export CRUZX_SIGNING_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

The key must encode to at least 32 bytes. Do not set a fixed key in `.env`, shell history shared with others, source control, or CI logs.

Starting the HTTP server:

```bash
uv run uvicorn app.main:app --reload --host 127.0.0.1
```

The health endpoint requires no key:

```bash
curl http://127.0.0.1:8000/health
```

Create a local proof:

```bash
curl --fail-with-body \
  -H 'Content-Type: application/json' \
  -d '{"change_id":"demo-001","tests_passed":true,"checks":["unit"]}' \
  http://127.0.0.1:8000/proof
```

This field is caller-controlled. A successful response means only that the local engine signed the supplied JSON under the configured key.

## Local library use

```python
from app.proof import ProofEngine

engine = ProofEngine(signing_key="replace-with-a-random-key-of-32-or-more-bytes")
payload = {
    "change_id": "example-001",
    "tests_passed": True,
    "checks": ["unit"],
}

proof = engine.generate(payload)
assert engine.verify(proof, payload)
assert not engine.verify(proof, {**payload, "tests_passed": False})
```

For a one-off in-process format demonstration:

```bash
uv run python scripts/acceptance.py
```

The script uses an ephemeral key and writes `proof.json`; it is not independent verification.

## Testing

```bash
uv run pytest -n auto --cov=app --cov-fail-under=80 --cov-report=term-missing
uv run ruff check . --no-fix
uv run mypy app/ --strict
uv run bandit -r app -lll
```

Run the broader repository gate:

```bash
make verify
```

`make verify` is a local convenience target. Individual failures stop execution; the target must not be described as passed when a command was skipped or swallowed.

Build artifacts locally:

```bash
make package
python -m zipfile -l dist/*.whl
```

## Troubleshooting

**`Proof signing is not configured`**

Set `CRUZX_SIGNING_KEY` in the shell that starts the application.

**`signing key must contain at least 32 bytes`**

Generate a new key instead of padding or using a development placeholder.

**`uv sync --frozen` fails**

Confirm `uv.lock` matches `pyproject.toml`. Dependency changes must update the lock file through uv, then be reviewed.

**An acceptance or security command cannot run**

Record the exact command and error. Mark the check blocked or unknown; do not report it as passed.

**The API returns `422`**

Send a JSON object as the request body. Arrays and scalar values are rejected.

## Repository layout

```text
app/                 ProofEngine and optional FastAPI application
tests/               Unit, HTTP, and security behavior tests
scripts/             Local acceptance demonstration
policies/            Example policy data
docs/architecture.md Architecture and trust boundaries
docs/hardening.md    Security hardening procedure
docs/portfolio/      Portfolio planning documents
.github/workflows/   CI and build workflow
```

## Security

Read [SECURITY.md](SECURITY.md) for the vulnerability-reporting process and trust boundaries.

The project does not currently implement authentication, key rotation, evidence-source authorization, SBOM signing, or external provenance verification. Do not deploy the API as a public signing service without a separate security review and implementation of those controls.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for setup, validation, and pull-request requirements.

## Project roadmap

- [Architecture](docs/architecture.md)
- [Hardening procedure](docs/hardening.md)
- [ProofForge project plan](docs/portfolio/apollox3-project-plan.md)
- [Portfolio strategy and roadmap](docs/portfolio/strategy-and-roadmap.md)

## License and attribution

This repository is licensed under the [Apache License 2.0](LICENSE).

[NOTICE](NOTICE) contains the repository's current copyright attribution. Third-party attribution has not been synthesized from dependency licensing. Review dependency licenses before redistribution and add a maintained third-party attribution file if required.
