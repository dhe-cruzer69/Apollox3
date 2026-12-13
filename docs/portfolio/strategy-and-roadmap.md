# CruzX product portfolio strategy

**Status:** concept portfolio; demand validation is outstanding
**Decision rule:** specify 25 differentiated products, but create no new repository until its product passes the validation gates below.

## Executive decision

Treat the 25 entries below as testable product hypotheses, not a commitment to build 25 products. The supplied portfolio audit reports that implementation evidence is concentrated in Onyx3, Nexusx3, Apex3, Vertex3, Apollox3, Keystonex3, and Matrix3. It also reports no independent stars, forks, or external PR authors. Those facts support a focused validation program, not a claim of market traction.

The only code inspected for this plan is the current Apollox3 checkout. Its Python package has a small HMAC-based proof generator, a FastAPI surface, tests, and a GitHub Actions workflow. The workflow's `attest` job builds and uploads a placeholder file; it does not create a signed build attestation. The README correctly says the project is an early prototype. Plan Apollox3 as an **evidence-policy verifier** that consumes established provenance rather than as a provenance authority that signs caller-provided claims. This is a technical direction, not a validated product-market choice.

## Research findings and validation status

### Verified technical constraints

- GitHub's artifact-attestation documentation describes signed provenance tied to repository, workflow, commit, and triggering event. It requires explicit workflow permissions and an attestation step for the artifact. It also says an attestation must be verified to provide value and is not a guarantee that the artifact is secure.
- GitHub documents reusable workflows plus attestations as a path to SLSA Build Level 3, with verification available through `gh attestation verify`. This is a standard integration point; ProofForge should not reimplement Sigstore signing or claim a SLSA level on its own.
- The Apollox3 implementation hashes caller-supplied JSON and signs its own manifest with a configured HMAC key. Its `status` derives from `payload.tests_passed`; this is not independent evidence that a workflow ran. Its acceptance script uses a temporary key and simulated data. Those are useful format tests only.
- The repo's current CI `attest` job writes a placeholder text file and uploads it. It does not attest a release artifact.

### Still unvalidated

No customer interviews, adoption telemetry, willingness-to-pay study, competitive win/loss analysis, or usability test was available in this workspace. The 25 concepts are therefore **researchable hypotheses**, not market-validated product specifications. Validate demand and willingness to adopt before creating product repositories or promising delivery.

### Research references

- GitHub, [Artifact attestations](https://docs.github.com/en/actions/concepts/security/artifact-attestations) — provenance claims, verification requirement, SLSA context, and limits.
- GitHub, [Using artifact attestations to establish provenance](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/use-artifact-attestations) — workflow permissions and attestation steps.
- GitHub, [Using artifact attestations and reusable workflows to achieve SLSA Build Level 3](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/increase-security-rating) — reusable workflow and verifier model.
- Apollox3, `README.md`, `app/proof.py`, `scripts/acceptance.py`, `.github/workflows/ci.yml`, and tests — implementation evidence inspected in this checkout.

## Twenty-five differentiated product specifications

These are concise product cards to compare and validate. Each includes the customer problem, a distinct boundary, an MVP shape, and a plausible architecture. None implies an existing repository or implemented product unless explicitly marked as a candidate.

| # | Product hypothesis | Differentiation and target user | MVP and architecture |
|---|---|---|---|
| 1 | **ProofForge Evidence Gate** | Release engineers need provenance policy checks that turn signed build claims into an actionable allow/deny decision. It consumes upstream attestations; it does not sign arbitrary claims. **Candidate: Apollox3.** | CLI plus YAML policy; verify a release artifact with `gh attestation verify`; enforce repository/workflow/commit allowlists; emit a JSON decision report. Keep HMAC demo output clearly non-authoritative. |
| 2 | **Fleet CI Health** | Maintainers of many repos need normalized CI health rather than a stream of per-repo badges. | Read-only GitHub Actions API collector, scheduled snapshots, freshness/status model, and a small dashboard; start with 5 explicitly configured repositories. |
| 3 | **Workflow Drift Guard** | Platform teams need to find inconsistent permissions, unpinned actions, and missing gates across workflows. Distinct from CI health: static configuration policy, not run-status monitoring. | Parse workflow YAML, evaluate a versioned ruleset, produce annotated findings; no automatic edits in MVP. |
| 4 | **Benchmark Regression Gate** | Performance teams need reproducible, budgeted regression decisions across CI runs. **Candidate: Apex3, subject to source inspection.** | Benchmark runner adapter, fixed workload/config metadata, baseline comparison, noise tolerance, and PR summary; first support one language/runtime. |
| 5 | **Reproducible Dev Environments** | Small teams lose time to inconsistent local toolchains. | Declare runtimes and commands in one config, bootstrap a container/devcontainer, and run a health check; no general-purpose environment orchestrator. |
| 6 | **Test Impact Planner** | Large repositories need faster feedback by selecting tests affected by a change without hiding required release tests. | Build a dependency map from coverage/import data, suggest tests for PR feedback, retain full-suite release gate; initially advisory only. |
| 7 | **Flaky Test Evidence** | CI owners need reproducible evidence for flaky failures instead of blanket retries. | Ingest test result history, cluster by test and failure signature, display retry history and confidence; no autonomous code edits. |
| 8 | **Coverage Change Guard** | Reviewers need to see whether a patch reduces meaningful coverage, not just repository-wide percentages. | Parse a supported coverage format, compare changed lines against baseline, annotate PR; fail only on configured changed-line threshold. |
| 9 | **Dependency Upgrade Planner** | Maintainers need safe, reviewable upgrade batches with compatibility evidence. | Read lockfiles and advisories, group updates by risk and dependency graph, run configured test commands, produce a proposed batch; never auto-merge. |
| 10 | **SBOM Release Desk** | Release owners need an SBOM attached to the exact shipped artifact and a readable inventory diff. | Generate CycloneDX or SPDX for one packaging ecosystem, bind it to artifact digest, and compare release-to-release; do not claim a clean SBOM means safe software. |
| 11 | **License Policy Lens** | OSS teams need explainable license decisions for transitive dependencies. | Parse package metadata and an explicit allow/deny/exception policy, produce traceable dependency paths; legal conclusions remain with the organization. |
| 12 | **API Compatibility Sentinel** | Library maintainers need to detect breaking public API changes before a release. | Extract public API for one language, compare to prior tag, classify removals/signature changes, and attach a human-reviewed report to PRs. |
| 13 | **Migration Rehearsal** | Application teams need evidence that a database migration works on representative data. | Disposable database, sanitized fixtures, migration runner, rollback/reapply check, and machine-readable result; no production credentials or data. |
| 14 | **Config Drift Auditor** | Operators need to compare intended config with deployed config without another full control plane. | Import declarative files and read-only snapshots, normalize, diff, and identify owner; first support one config format. |
| 15 | **Container Base Refresh** | Image maintainers need to update base images with tested compatibility rather than chase tags manually. | Detect stale base digest, open a proposed update, build/test and compare image metadata; require human approval. |
| 16 | **Release Evidence Bundle** | Maintainers need one release packet linking changelog, tests, artifact, SBOM, and provenance. | Assemble links and digests for a GitHub release from existing outputs; fail closed when any required evidence is absent. |
| 17 | **Docs-Code Consistency Check** | Users need documentation examples that still match actual APIs and commands. | Execute a bounded set of repository-owned examples in CI, report stale snippets; no generative rewriting in MVP. |
| 18 | **Maintainer Triage Queue** | Small OSS teams need deduplicated actionable issue intake, not another chatbot. | Label and group issues using transparent rules, show age/owner/repro status, and let maintainers approve changes. |
| 19 | **Repository Onboarding Kit** | New contributors need a reliable first run across language-specific projects. | Generate a human-reviewed setup guide and smoke-test its commands in a clean environment; no mass repo creation. |
| 20 | **Secret Exposure Response Coach** | Maintainers need a clear incident checklist when a scanner finds a credential. | Map finding type to revocation/rotation steps and audit checklist; do not repeat or store secret values. |
| 21 | **Action Pinning Updater** | GitHub Actions users need safe digest pin refreshes with provenance and review. | Compare action tags to immutable SHAs, propose a patch with upstream release notes, and run workflow syntax checks; no unattended merge. |
| 22 | **Cross-Repo Contract Monitor** | Teams with multiple services need a view of declared API/schema compatibility. | Collect versioned OpenAPI or schema contracts, validate producer-consumer compatibility in CI, and publish dependency edges. |
| 23 | **Artifact Retention Planner** | CI owners need to reduce storage cost without deleting release evidence. | Inventory artifact age, size, retention labels, and provenance status; recommend policy changes before implementing deletion. |
| 24 | **Open-Source Reach Ledger** | Maintainers need to distinguish owner activity from external adoption signals. | Combine public releases, external contributors, outside PRs, and available traffic data; expose missing/blocked analytics rather than infer popularity from stars. |
| 25 | **Policy Test Harness** | Platform teams need confidence that policy changes reject bad inputs and preserve accepted ones. | Fixture-driven policy tests, golden decision reports, and CI integration; focus on repeatable policy evaluation, not policy authoring UI. |

### Differentiation guardrails

- #1 verifies trust claims; #2 monitors execution health; #3 statically audits workflow configuration. Do not collapse these into one unclear “DevSecOps platform.”
- #4 measures runtime performance; #8 measures coverage impact; #6 optimizes test selection. Keep the decision criteria independent and observable.
- #10 inventories components; #11 evaluates licensing; #16 assembles release evidence. They may share data formats but have separate buyer jobs.
- #18 supports human triage; #20 guides credential response. Neither should autonomously perform high-impact actions.
- Product concepts can share libraries and reusable workflows. A shared implementation does not require separate repositories.

## Validation and portfolio selection

### Stage 0: evidence and discovery

1. For each concept, identify one user role, one painful recurring task, current workaround, and measurable cost.
2. Review at least three established alternatives and record what they do, their limitations, and whether the concept is a feature rather than a standalone product.
3. Conduct at least five problem interviews per shortlisted concept. Ask for recent examples and current workarounds; do not pitch first.
4. Prototype the riskiest workflow as a CLI, static mock, or manual concierge test inside an existing repository.
5. Record evidence and counter-evidence in each spec. Do not create a repository in this stage.

**Advance gate:** at least three independent teams report the same recurring problem, two agree to test a prototype, and one measurable success criterion can be instrumented. These are portfolio operating thresholds, not claims that research has already met them.

### Stage 1: controlled prototypes

Shortlist at most five concepts. Based only on the supplied audit—not a new code review—prioritize prototype validation for Onyx3, Vertex3, Apex3, Apollox3, and Keystonex3. First inspect each source tree, tests, issue state, license, CI, and claims before assigning its implementation. Keep prototypes in current repositories.

**Advance gate:** a working end-to-end demo, repeatable tests, documented scope and limitations, two external design partners completing the task, and evidence that the solution is materially better than a built-in platform feature or existing tool.

### Stage 2: select up to three products

Score each prototype (0–5, with evidence links) on pain frequency, user validation, differentiation, buildability, maintenance burden, trust/safety, distribution, and fit with existing code. Product-market evidence and differentiation weigh more than repository activity or stars. Require a written go/no-go decision. Do not start all five.

**Advance gate:** named maintainer, release-quality test plan, support/maintenance budget, one reproducible public demo, at least one external adopter, and a versioned roadmap.

### Stage 3: release one or two

Create or repurpose a repository only when a product has a distinct release boundary, owner, license, CI, security policy, and users who need to adopt it independently. Prefer consolidating overlapping or empty repositories rather than adding new ones. Publish stable releases and measure external contributors, repeat usage, issue resolution, and adoption telemetry where available.

### Multi-repository roadmap

| Stage | Timebox | Portfolio work | Repo policy | Exit evidence |
|---|---:|---|---|---|
| 0. Verify | 2 weeks | Audit the 25 cards against source, user problem, alternatives, and existing repo overlap. Inspect the five candidate repos before mapping concepts to names. | No new repos; preserve generated issue records; repair stale-report sources separately from product work. | Evidence ledger and five or fewer shortlisted hypotheses. |
| 1. Prototype | 4–6 weeks | Prototype up to five workflows in existing repos; each has one user outcome and a falsifiable success metric. | Reuse existing code only where it fits. No shared framework build-out until two prototypes need the same primitive. | User tests, passing tests, and a documented go/no-go for each. |
| 2. Focus | 6–8 weeks | Select at most three products by evidence-weighted score; harden architecture and operational ownership. | Keep products in existing repositories unless separate release needs are demonstrated. Share versioned actions/libraries only after stable contracts emerge. | Reproducible demos, release candidates, external design partners. |
| 3. Ship | 8–12 weeks | Publicly release one or two products; document setup, threat model, limitations, and support boundaries. | New repo only if the product boundary, owner, release cadence, and adoption case are clear. Archive or consolidate inactive duplicates. | Stable release, verified artifacts, support owner, repeat usage signal. |
| 4. Review | Quarterly | Re-score; invest, maintain, merge, or archive based on observed use and maintenance cost. | No repository is retained solely to preserve a portfolio count. | Decision log and current, non-stale portfolio inventory. |

## Portfolio operating rules

- Every project page states implemented behavior, evidence source, limitations, and what is not implemented.
- Separate prototype/demo output from production evidence and release artifacts.
- Default to least-privilege CI permissions and pinned third-party actions.
- Use a single shared workflow only after at least two active projects need the same stable interface.
- Track outside adoption separately from owner stars, owner PRs, bot PRs, and internal CI activity.
- Automated reports must disclose their data timestamp, source freshness, and collection failures; never publish stale snapshots as current.
- Sunset criteria are defined before launch: no maintainer, no external use after a stated evaluation period, or maintenance cost exceeding demonstrated value triggers archive/merge review.
