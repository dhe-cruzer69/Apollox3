# Security Hardening Procedure

This document describes the hardening work and verification order for Apollox3. It distinguishes required changes from planned controls and prevents check status from being inferred without execution.

## 1. Establish a clean baseline

```bash
git switch main
git pull --ff-only
git status --porcelain
git switch -c beast-mode/apollox3-hardening
```

Record the starting commit and preserve existing test or security logs. Do not rewrite history or delete failure evidence.

## 2. Remove false-green behavior

Search for command swallowing and unsupported success claims:

```bash
rg '(\|\| true|set -e|cosign|CycloneDX|BLACKSTEEL|PASSED|5.star)'
```

Requirements:

- Every CI or Makefile command must have an explicit success or failure behavior.
- Coverage, lint, typing, security, secret, and package build gates must fail closed.
- `make verify` must not print success unless every prerequisite ran and passed.
- Documentation must say whether a tool is implemented or planned.

## 3. Protect CI permissions and actions

The workflow should use:

- `permissions: contents: read` at workflow level.
- Job-specific elevated permissions only for the exact job that needs them.
- `persist-credentials: false` on checkout.
- Immutable commit SHAs for third-party actions.
- Explicit job and step timeouts.
- Concurrency cancellation that prevents stale PR runs.

If a future attestation step requires `id-token: write` or `attestations: write`, scope it to that job and document the exact action and verifier.

## 4. Protect signing keys

Local development:

```bash
export CRUZX_SIGNING_KEY="$(python -c 'import secrets; print(secrets.token_hex(32))')"
```

Requirements:

- Never commit the key or a fixed example.
- Never print the key or include it in proof reports.
- Reject keys shorter than 32 bytes.
- Use separate keys for development and production.
- Define rotation, revocation, and incident handling before production use.

The current API still lacks authentication and authorization. Do not expose it publicly until those controls exist.

## 5. Bound evidence and policy

Before implementing an external release gate:

- Move `tests_passed` out of the caller-controlled trust boundary.
- Authenticate or cryptographically bind test evidence to a commit and workflow.
- Enforce a strict policy schema and reject unknown fields.
- Verify artifact bytes with a cryptographic digest.
- Verify the signer identity and workflow constraint with a separate trust root.
- Return deterministic error codes and reasons.
- Keep test double and fixture evidence separate from live verification.

Do not represent the HMAC result as a test result or build provenance.

## 6. Implement SBOM and provenance only when verified

An SBOM implementation requires:

- A reproducible generation command.
- A pinned or locked SBOM tool.
- A valid generated SBOM artifact.
- CI upload and retention settings.
- A verification command.
- Clear disclosure of platform and tool limitations.

Attestation implementation requires:

- A real build artifact.
- An attestation step tied to that exact artifact.
- Least-privilege OIDC and attestation permissions.
- An independent verification command.
- A success criterion that includes signer and workflow identity.

No placeholder text file may be described as an attestation.

## 7. Dependency and license review

```bash
uv export --no-hashes --all-extras --no-emit-project \
  --format requirements.txt -o "$RUNNER_TEMP/audit-requirements.txt"
uv run pip-audit --strict --desc -r "$RUNNER_TEMP/audit-requirements.txt"
```

Before release:

- Review direct and transitive license obligations.
- Verify the existing Apache-2.0 license.
- Preserve `NOTICE`.
- Do not invent ownership or third-party attribution.
- Add attribution only after a review of dependency metadata and redistributables.

## 8. Clean-environment validation

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -U pip
python -m pip install -e ".[dev]"
make verify
make package
uv run python scripts/acceptance.py
```

Expected evidence:

- Exact command output or retained CI logs.
- Test and coverage results.
- Ruff, mypy, Bandit, dependency audit, secret scan, and package build outcomes.
- A package inventory for `dist/`.
- A list of checks that are blocked or unavailable.

Any failure must remain visible in the evidence report.

## 9. Pull-request review checklist

- The diff is limited to the authorized files or documented follow-up.
- Failure evidence is preserved.
- CI workflow syntax is valid.
- All changed targets execute in a clean environment.
- Security claims are matched to implemented controls.
- README status and limitations are accurate.
- License and attribution changes are reviewed.
- No merge or deployment occurs before human approval.
