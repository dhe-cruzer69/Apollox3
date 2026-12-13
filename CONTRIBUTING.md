# Contributing to CruzX ProofForge

## Development setup

Requirements:

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- Git

```bash
git clone https://github.com/dhe-cruzer69/Apollox3.git
cd Apollox3
make bootstrap
export CRUZX_SIGNING_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

`make bootstrap` creates the frozen environment and installs the pre-commit hook.

## Validation

Run the smallest relevant test first, then the complete local gate:

```bash
uv run pytest tests/test_proof.py tests/test_proof_security.py
make verify
make package
```

`make verify` runs tests, coverage, Ruff, mypy, Bandit, pip-audit, Trivy, Gitleaks, and the local acceptance script. `make package` runs the real Python build and produces `dist/`.

No `|| true`, no advisory-only replacement, and no success message may conceal a failing command. A target that cannot run on the maintainer's environment must be documented as blocked, not reported as passed.

## Pull request checklist

- Keep changes focused and describe the problem, implementation, and verification evidence.
- Add or update tests for behavior changes.
- Do not weaken coverage, lint, type, secret, dependency, or security thresholds.
- Do not commit `.env`, keys, proof fixtures containing secrets, or generated output.
- Do not claim HMAC signatures or CI checks as independent build provenance.
- Update README and documentation when behavior or limitations change.
- Preserve failure logs and test evidence for failed validation.

## Security-sensitive changes

For key handling, authentication, policy evaluation, artifact verification, CI permissions, or action pinning, include a threat-model impact section in the pull request. Report vulnerabilities through the private process in [SECURITY.md](SECURITY.md).
