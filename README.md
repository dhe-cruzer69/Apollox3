# Apollox3

![CI](https://github.com/dhe-cruzer69/Apollox3/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/license-Apache%202.0-blue)

**Don't merge AI code until it proves itself.**

An early Python implementation exploring proof artifacts for AI-generated code changes, with a FastAPI surface, policy configuration and GitHub Actions workflow.

## Current implementation

- Two application modules: `app/main.py` and `app/proof.py`.
- Two test files covering the proof engine and HTTP surface.
- A default policy document at `policies/default.yaml`.
- A CI workflow with SHA-pinned actions, checkout credential persistence disabled, linting, type checking, tests, dependency auditing and Bandit.

## Quickstart

```bash
git clone https://github.com/dhe-cruzer69/Apollox3
cd Apollox3
uv sync --all-extras
uv run pytest
```

The local Makefile's `test` target sets a 90% coverage floor. The GitHub Actions workflow currently sets an 80% floor; these thresholds are not the same.

## Verification limitations

This repository is an early prototype and is **not production-ready**.

- `scripts/acceptance.py` supplies `tests_passed: true` as fixed sample input. It does not independently run or inspect the test suite.
- `app/proof.py` computes SHA-256 digests and a custom SHA-256 value over a key-and-digest string. This is not HMAC or a standard digital signature. The default development key is not suitable for production.
- The acceptance script verifies its own generated sample using the same implementation; its `verified` status is not independent proof that tests or policy checks passed.
- The Makefile suppresses failures from `pip-audit`, Trivy and Gitleaks with `|| true`. Therefore a successful `make verify` does not establish that all three tools passed.
- The CI workflow has stricter, unsuppressed dependency-audit and Bandit steps, but its acceptance script still uses the simulated test result described above.
- The CI workflow's coverage threshold is 80%; the local Makefile threshold is 90%.
- The `attest` CI job currently creates and uploads a placeholder text artifact. It does not perform cosign signing or produce verified SLSA provenance. The Makefile's CycloneDX command suppresses errors.
- `make bench` references a missing script and suppresses failure. `make package` and `make demo-pr` reference scripts that are not present.

Read the workflow and source before treating any generated artifact or status as evidence.

## Security

Report vulnerabilities privately through GitHub Security Advisories. Do not use the development signing key for real artifacts.

## License

Apache-2.0
