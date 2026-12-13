# Apollox3 / ProofForge project plan

**Selection basis:** this is the project currently available for implementation in this checkout, not a conclusion that it is the portfolio's strongest market opportunity. The supplied portfolio audit names Onyx3 and Vertex3 as stronger readiness candidates. Product demand for ProofForge remains unvalidated.

## Product definition

**Working product:** ProofForge Evidence Gate
**User:** release engineer or repository maintainer who needs to decide whether a built artifact came from an approved repository, commit, and workflow.
**Job:** verify an artifact's published provenance against a small, explicit policy and provide a reviewable decision.
**Differentiator hypothesis:** turn established artifact attestations into a consistent, fail-closed policy result across repositories, without reimplementing signing or claiming that an attestation proves software is safe.

### Non-goals

- Proving code is secure, correct, or free of vulnerabilities.
- Trusting caller-provided booleans such as `tests_passed: true` as test evidence.
- Replacing GitHub Actions, Sigstore, `gh attestation verify`, SBOM generators, or vulnerability scanners.
- Claiming SLSA levels or independent provenance while using a local HMAC signature.
- Multi-forge support, a hosted control plane, autonomous merges, or organization-wide deployment in the first MVP.

## Current-state assessment

### Existing assets

- Python 3.11+ package with FastAPI, Pydantic, pytest, and a `ProofEngine`.
- Unit, HTTP, and security behavior tests.
- A policy YAML placeholder and CI checks for lint, type checking, coverage, dependency audit, and Bandit.
- SHA-256 payload digest and HMAC-SHA256 manifest signature.

### Gaps to close before public claims

- Current proof status is derived from the caller's `tests_passed` field; the signature only proves that a key holder signed the manifest.
- Current `verify` checks the payload digest, key identifier, and manifest HMAC, but does not check a GitHub attestation, workflow identity, artifact provenance, or that tests ran.
- CI's `attest` job uploads a placeholder tarball and produces no signed attestation.
- The acceptance script uses simulated evidence and a temporary key. It is an in-process format check only.
- Existing policy keys are not yet a complete runtime decision policy; `adapters: python, javascript` is not implemented by the visible proof engine.
- `main.py` exposes an optional HTTP endpoint, but a hosted API is not needed to validate the product hypothesis.

**Immediate language rule:** until the MVP below is implemented and independently verified, describe existing output as a “locally HMAC-signed demo manifest,” never as verified build provenance.

## MVP architecture

```text
GitHub Actions release workflow
  ├─ checkout pinned source at the release commit
  ├─ run required build and test jobs
  ├─ build a real distributable (initially the Python wheel)
  └─ generate GitHub artifact attestation for that exact file
           │ artifact + attestation
           ▼
ProofForge CLI
  ├─ hash the local artifact
  ├─ call/consume `gh attestation verify`
  ├─ enforce allowlisted owner, repository, signer workflow, and expected commit
  ├─ apply versioned YAML policy; fail closed on missing/ambiguous evidence
  └─ write a deterministic JSON decision report and human-readable summary
           │
           ▼
Consumer or release job accepts/rejects artifact based on exit status
```

### Component responsibilities

1. **Producer workflow:** builds the actual release artifact only after required checks pass. Grants `id-token: write` and `attestations: write` only to the attestation job; grants `contents: read` as needed. Do not grant write permissions to the whole workflow by default.
2. **Verifier adapter:** invokes the documented GitHub CLI verifier with explicit owner/repository and signer workflow constraints. Capture the verifier's exit status and documented machine-readable output; do not infer identity from untrusted artifact metadata.
3. **Policy evaluator:** validates a strict, versioned schema. MVP policy fields: accepted owner, repository, signer workflow path, artifact name/path, and optional expected commit/ref. Unknown fields and absent required identity fail closed.
4. **Decision report:** records artifact SHA-256, policy version, verifier result, verified signer identity, source commit, workflow reference, timestamp, and failure reason. Report does not include credentials or signing secrets.
5. **CLI interface:** `proofforge verify ARTIFACT --policy POLICY.yaml --json-out REPORT.json`. Exit `0` only on a verified artifact satisfying policy; nonzero exit on verifier error, invalid policy, missing evidence, or mismatch.
6. **Optional API:** defer. Keep FastAPI only if a real adopter demonstrates a server-side integration need. Do not expose an unauthenticated signing endpoint as the trust boundary.

### Trust boundaries

- The artifact bytes, attestation, GitHub identity, workflow identity, and policy are distinct inputs; verify each rather than trusting embedded `status` fields.
- HMAC remains a local integrity/demo mechanism only. It is not the MVP's provenance root of trust.
- The verifier depends on GitHub's attestation verification chain and the caller's configured trust policy. Document platform availability and offline verification limitations.
- Secrets are not required to sign via GitHub's keyless attestation flow; use the platform's OIDC and attestation permissions as documented.
- The tool's verdict means “these provenance claims satisfy this policy,” not “the artifact is safe.”

## MVP requirements and acceptance criteria

### Functional

1. Build the project wheel in CI and attest that exact artifact on a release candidate.
2. Verify a valid artifact when owner, repository, signer workflow, and artifact digest match policy.
3. Reject an artifact with no attestation, a changed byte, untrusted repository, unexpected signer workflow, or policy mismatch.
4. Generate a machine-readable report with stable field names and specific failure reasons.
5. Support one repository and one Python artifact type; no generic adapter framework before a second use case is validated.
6. Provide a copy-paste consumer verification example using GitHub CLI.

### Quality and security

- Unit tests cover policy parsing, missing fields, wrong identities, digest mismatch, CLI error handling, and JSON report stability.
- Integration test uses a fixture or test double for verifier output; live GitHub verification is a separate manual release check, not a flaky unit test.
- CLI process execution uses argument arrays (no shell interpolation), bounded timeouts, and explicit error reporting.
- Validate the policy schema strictly and avoid broad exception handling or success-shaped fallbacks.
- No tokens, keys, or sensitive environment values are written to reports or logs.
- CI permissions are least privilege; third-party actions remain pinned to immutable commit SHAs.
- Release acceptance includes a real artifact, verified attestation, documented command, and an independent reviewer following the consumer instructions.

### Success measures

- **Technical:** all required positive and negative verification cases pass; no mismatch can return success.
- **Usability:** at least two external maintainers complete the consumer verification path without a maintainer debugging their setup.
- **Value:** one adopter integrates the gate into a release process and can identify a policy mismatch that was previously hard to detect.
- **Maintenance:** one named maintainer, supported CLI/OS matrix, dependency update path, and documented response for platform/verifier failures.

## Delivery plan

| Milestone | Work | Exit criteria |
|---|---|---|
| 0. Validate problem (1–2 weeks) | Interview release engineers/maintainers; inspect alternatives and built-in GitHub capabilities; test a manual `gh attestation verify` workflow against an actual release artifact. | Three users describe the same painful release-verification gap; two agree to prototype; documented differentiation from native GitHub verification. Otherwise stop or reposition. |
| 1. Correct claims and scope (1 week) | Update project description/README to distinguish local HMAC demo from verified provenance; define policy schema and threat model; decide whether FastAPI is retained. | Public claims match implementation; accepted policy example and threat model reviewed. |
| 2. Thin vertical slice (2–3 weeks) | Build wheel, generate attestation in a narrowly permissioned workflow, verify it by hand and from a CLI prototype, emit decision JSON. | A real release artifact passes; tampered artifact and wrong workflow fail. |
| 3. Productize CLI (2–3 weeks) | Implement strict config, verifier adapter, deterministic report, exit codes, diagnostics, unit/integration tests, and consumer docs. | Acceptance tests pass; two external users complete setup; no claims exceed verified evidence. |
| 4. Release candidate (2 weeks) | Pin dependencies/actions, run security and packaging checks, publish tagged pre-release, collect usability feedback. | External verification succeeds from clean environment; maintainer and support boundary are documented. |
| 5. Go/no-go | Re-score against other portfolio prototypes, especially Onyx3 and Vertex3, using evidence rather than repository activity. | Continue only with an adopter, differentiated need, and funded maintenance owner; otherwise keep as a small library/demo or archive. |

Timeboxes are planning estimates, not delivery commitments. Milestones can stop early if the problem or differentiation is disproven.

## Risks and mitigations

| Risk | Mitigation |
|---|---|
| Native GitHub CLI already solves the core verification task | Validate a distinct policy/reporting need before investing; if absent, contribute docs/examples rather than launch a separate product. |
| Attestation is mistaken for a security guarantee | Wording and report say exactly what identity/provenance was verified; explicitly disclaim code safety. |
| False confidence from existing HMAC API | Mark legacy demo output non-authoritative; avoid using it as a release verifier; deprecate only after compatibility needs are known. |
| GitHub platform dependency or verifier output changes | Pin/test supported CLI behavior, show verifier errors as errors, document supported versions, and keep adapter boundary narrow. |
| Overbuilding multi-forge abstractions | Ship one GitHub Actions flow first; require a concrete second adopter before adding another provider. |
| More repositories dilute maintenance | Keep work in Apollox3; create a separate repository only after distinct release ownership and external adoption are demonstrated. |

## Evidence references

- GitHub, [Artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations).
- GitHub, [Generate provenance for builds](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations).
- GitHub, [Attestations with reusable workflows and SLSA Build Level 3](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/increase-security-rating).
- Current implementation baseline: `README.md`, `app/main.py`, `app/proof.py`, `scripts/acceptance.py`, `policies/default.yaml`, `.github/workflows/ci.yml`, and `tests/`.
