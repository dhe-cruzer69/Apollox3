# cruzx-proofforge

![CI](https://github.com/dhe-cruzer69/Apollox3/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-blue)

**Proof artifacts for AI-assisted code changes — with explicit evidence boundaries.**

This repository is `dhe-cruzer69/Apollox3`. The implemented Python package and HTTP service retain the name `cruzx-proofforge`.

## Implemented

- Two application modules: `app/main.py` and `app/proof.py`.
- Unit and HTTP tests for the proof engine and API surface.
- A default policy document at `policies/default.yaml`.
- SHA-256 payload digests and HMAC-SHA256 proof signatures.
- A CI workflow with pinned actions, linting, type checking, tests, secret scanning, dependency auditing and Bandit.

## Quick start

```bash
git clone https://github.com/dhe-cruzer69/Apollox3.git
cd Apollox3
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

Generate a key with at least 32 bytes and keep it outside source control:

```bash
export CRUZX_SIGNING_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
python -m pytest -q
```

## Verification boundary

This repository is an early prototype and is **not production-ready**.

- A valid HMAC proves manifest integrity relative to the configured key. It does not independently prove that tests ran or passed.
- `scripts/acceptance.py` uses simulated input and an ephemeral key. It is a format check, not durable or independent verification.
- `make verify` does not add independent test execution, cosign signing, SBOM attestation, or third-party provenance.
- The `attest` job uploads a placeholder artifact. It does not produce verified SLSA provenance or cosign signatures.
- The CI coverage threshold is 80%; the local Makefile test target uses 90%.
- CI test success establishes only that the workflow's checks passed in that run.

Read the workflow and source before treating any generated artifact or status as evidence.

## Product planning

- [CruzX portfolio strategy and multi-repository roadmap](docs/portfolio/strategy-and-roadmap.md)
- [Apollox3 / ProofForge project plan](docs/portfolio/apollox3-project-plan.md)

## Security

Report vulnerabilities privately through GitHub Security Advisories. Do not commit the signing key or reuse a development key for real artifacts.

## License

Apache-2.0
