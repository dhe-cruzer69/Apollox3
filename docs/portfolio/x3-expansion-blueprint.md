# CruzX X3 repository expansion blueprint

**Status:** design proposal; no repository has been created and no GitHub settings have been changed.
**Decision:** treat the 25 names as product hypotheses, not a commitment to create 25 repositories.
**Review order:** CyberWolvX3 → IronKrakX3 → NeuRavX3 → AutoMantX3 → FinLevX3.

## Executive direction

Build and validate one product at a time. First inspect and map the existing repositories, validate a recurring user problem, and prototype in the best-fitting existing repository. Create a new repository only when a product has a distinct user, release boundary, maintainer, and evidence of demand. Keep shared protocols and APIs optional; none of the products should require another CruzX repository to be installed.

The five proposed flagships are research priorities, not approved repository creations. Existing inventory overlap is high enough that code and repository ownership must be audited before implementation is assigned. In particular, do not create a second MCP gateway, agent runtime, evaluation runner, infrastructure planner, or code-evidence product without first deciding whether the existing project should be extended, renamed, consolidated, or retired.

## Repository name and overlap checks

Checked the 41 repositories returned by `gh repo list dhe-cruzer69 --limit 200` and searched public GitHub repository names for all 25 proposals on 2026-12-13. No exact public search results or exact names in the owned inventory were returned. This is **not a guarantee that a name is available**: GitHub search may omit private or unindexed repositories, and a name can be reserved or become unavailable before creation. Recheck immediately before any repository creation.

The overlap screen below uses repository names and descriptions from the owned inventory, not a source-level audit. “Audit first” means inspect code, tests, activity, license, CI, issues, and ownership before selecting a product boundary.

| Proposal | Existing inventory requiring overlap review | Initial disposition |
|---|---|---|
| NeuRavX3 | Helixx3, Orionx3, Fusionx3, Prismx3, Flux3, Onyx3 | Audit first; likely a composition or product boundary decision, not a clean new platform. |
| AutoMantX3 | Forgex3, Keystonex3, Pulsex3 | Audit first; distinguish general workflow durability from agent orchestration and scheduled portfolio automation. |
| CyberWolvX3 | Deltax3, Sentinelx3 | Audit first; define security-operations use cases beyond scanning, policy, and secrets. Sentinelx3 has no inventory description. |
| IronKrakX3 | Apex3, Falconx3, Beaconx3 | Audit first; separate reliability operations from shared runtime, infrastructure planning, and deployment. |
| FinLevX3 | No obvious match from inventory descriptions | Candidate for discovery; financial data sources, licensing, and target user still need validation. |
| AgentForgeX3 | Onyx3, Pulsex3, Vertex3, Cometx3, Blazex3, Flux3 | Strong overlap; require a concrete distinction from existing agent orchestration, sandboxing, capability, and memory work. |
| EvalGuardX3 | Vortex3, Apex3 | Strong overlap; inspect Vortex3 before proposing another evaluator. |
| PromptVaultX3 | Genesisx3, Flux3 | Possible overlap; governance and versioned prompt lifecycle may be distinct, but verify existing features first. |
| MCPShieldX3 | Matrix3, Complex3, Dynamox3 | Direct overlap; presume consolidation or an adapter inside an existing gateway until evidence says otherwise. |
| ModelFleetX3 | Fusionx3, Helixx3, Prismx3 | Audit first; deployment lifecycle may be distinct from inference abstraction, edge packaging, and routing. |
| DataSentinelX3 | Corex3 | Possible overlap; inspect current data/search and analytics boundaries. |
| FlowPilotX3 | Forgex3, Pulsex3, AutoMantX3 (proposed) | Strong overlap; decide whether this is a runtime library, product feature, or independent workflow platform. |
| CloudKrakX3 | Falconx3, Beaconx3, Apex3 | Strong overlap; inspect infrastructure planning and deployment capabilities before scoping cloud governance. |
| SupplyLockX3 | Aurorax3, Apollox3 | Strong overlap; distinguish dependency/artifact verification from provenance and evidence policy. |
| CodeProofX3 | Apollox3 | Direct overlap; evaluate as an Apollox3 product direction, not a new repository by default. |
| TraceNovaX3 | Apex3, Echox3 | Possible overlap; inspect telemetry and audit/reporting interfaces. |
| CostKrakX3 | No obvious match from inventory descriptions | Candidate for discovery; start with read-only sample billing and AI usage data. |
| APIForgeX3 | Gatewayx3, Dynamox3 | Possible overlap; distinguish API lifecycle from templates/code generation and protocol conformance. |
| DevPortalX3 | Gatewayx3, Apex3 | Possible overlap; inspect project templates and shared runtime/catalog features. |
| RecoverX3 | No obvious match from inventory descriptions | Candidate for discovery; begin with local backup/restore verification and measured recovery evidence. |
| VisionKrakX3 | No obvious match from inventory descriptions | Candidate for discovery; needs a documented dataset and repeatable evaluation before model claims. |
| MechNovaX3 | No obvious match from inventory descriptions | Candidate for discovery; begin with offline sample data, not OT connectivity or control. |
| TwinForgeX3 | No obvious match from inventory descriptions | Candidate for discovery; simulation only in the initial release. |
| GreenPulseX3 | No obvious match from inventory descriptions | Candidate for discovery; pin and version emissions factors and preserve source lineage. |
| LearnKrakX3 | No obvious match from inventory descriptions | Candidate for discovery; validate learner outcomes and privacy requirements before collecting student data. |

## First five implementation plans

The plans below are staged design-to-prototype plans. Each begins with an existing-repository audit and a no-new-repository discovery gate. No implementation claim is made by this document.

### 1. CyberWolvX3 — defensive security operations

**User/job hypothesis:** a small security or platform team needs an auditable way to maintain authorized asset inventory, normalize findings from approved sources, track remediation, and export incident evidence.

**Boundary:** defensive evidence management and read-only posture assessment. No stealth, exploitation, credential collection, or unbounded discovery. Collectors must be explicitly configured, in scope, rate-limited, and read-only by default. Start with imported fixture data rather than network scanning.

**MVP sequence**

1. Audit Deltax3 and Sentinelx3; decide what existing modules or data formats can be reused without creating a runtime dependency.
2. Define tenant/account scope, asset identity, normalized finding, evidence provenance, severity rationale, and remediation state schemas.
3. Implement an offline import path for a documented JSON fixture format, with strict validation and source timestamps.
4. Add scope authorization before accepting a finding for an asset; expired or out-of-scope grants fail closed.
5. Add deduplication by stable source key, audit history, and a deterministic JSON/Markdown report.
6. Only after user validation, add one read-only collector behind the same import contract.

**Proposed architecture:** source adapter → input/schema validation → scope gate → normalized finding store → risk/case service → evidence export. The first prototype can be a Python library and CLI with SQLite; defer a web API, PostgreSQL, alerting, and dashboards until a validated user needs them.

**Security and reliability evidence:** negative tests for unknown/expired scope, malformed source records, duplicate input, stale evidence, and permission changes; reports must identify data source and collection time. Keep personal data and secrets out of logs. Add signed exports only when a concrete integrity requirement and key-management plan exist.

**Acceptance gate:** fixture-only end-to-end demo creates an asset record, rejects an out-of-scope finding, imports and deduplicates an in-scope finding, tracks remediation, and exports a reproducible evidence bundle with source provenance.

**Draft source files:** reviewable domain-only starting point is in [`drafts/cyberwolvx3/`](drafts/cyberwolvx3/README.md). It contains no network collector or scanner.

### 2. IronKrakX3 — infrastructure reliability

**User/job hypothesis:** operators need to compare declared infrastructure intent with read-only observations, detect drift, and preserve evidence for reliability reviews.

**Boundary:** reliability inventory, drift, and operational evidence; no autonomous destructive infrastructure changes. Audit Apex3, Falconx3, and Beaconx3 first and prefer a plugin or feature in an existing project if the interfaces align.

**MVP sequence:** support one declarative input format and local fixture snapshots; normalize resources; compute deterministic desired/observed differences; annotate ownership and last-seen timestamps; export a change report. Add cloud provider reads only after scope, credential storage, and rate-limit behavior are reviewed.

**Proposed architecture:** config parser → resource model → read-only provider adapter → drift engine → policy/report API. Provider credentials remain outside source and default to read-only roles.

**Acceptance gate:** fixtures demonstrate matching state, missing resource, changed configuration, stale observation, and unauthorized account rejection; no mutation API exists in the MVP.

### 3. NeuRavX3 — local-first AI platform

**User/job hypothesis:** developers want one local-first interface for approved model providers, retrieval, and bounded tool calls with clear policy and cost/latency telemetry.

**Boundary:** compose existing inference, memory, routing, and agent capabilities only if source-level interfaces prove suitable. Audit Helixx3, Orionx3, Fusionx3, Prismx3, Flux3, Onyx3, and the sandbox projects. Avoid a new “everything AI” monolith.

**MVP sequence:** define a provider-neutral request/response contract; implement one local provider adapter; add explicit provider allowlists and timeout/resource limits; support retrieval over a small local fixture corpus; prohibit tool execution unless a registered capability and approval policy allow it; emit trace IDs and model latency/cost metadata.

**Proposed architecture:** API/CLI → policy decision → provider router → local inference adapter, with retrieval and telemetry as optional ports. Keep model credentials outside logs; validate model output before downstream use.

**Acceptance gate:** local model success, unavailable-model failure, denied provider, unauthorized tool rejection, approved tool path using a test double, and reproducible retrieval fixture all pass integration tests.

### 4. AutoMantX3 — approval-controlled automation

**User/job hypothesis:** engineering teams need durable, reviewable workflows with retries and explicit human approval for sensitive steps.

**Boundary:** general workflow state and approval policy, not another agent task graph. Audit Forgex3, Keystonex3, and Pulsex3; test whether the distinct value belongs as an extension to existing orchestration.

**MVP sequence:** versioned declarative DAG schema; durable SQLite execution state; idempotency keys; bounded retries/timeouts; explicit pause/approve/reject; replay from checkpoints with duplicate-side-effect protection; audit event export. Defer visual workflow editor, Redis, and multi-worker deployment.

**Proposed architecture:** validated workflow definition → scheduler/state machine → bounded worker interface → approval gate → durable event log. Webhook intake, when added, requires signature verification and replay protection.

**Acceptance gate:** tests cover success, failure, retry exhaustion, cancellation, approval rejection, process restart/resume, and duplicate event delivery without duplicated side effects.

### 5. FinLevX3 — financial analysis and risk intelligence

**User/job hypothesis:** analysts need transparent, reproducible scenario analysis from licensed or user-provided financial data, with assumptions visible.

**Boundary:** analytical decision support, not investment advice, trade execution, or a claim of predictive certainty. Choose one user segment and one public/sample dataset before selecting feeds or financial calculations.

**MVP sequence:** ingest documented CSV fixtures; validate units, currency, dates, and missing values; version calculation assumptions; compute a narrow set of descriptive risk indicators; export a reproducible report showing source, timestamp, formula, and limitations.

**Proposed architecture:** source adapter → normalization/validation → versioned calculation library → scenario/report API. Keep external data providers optional and verify license/redistribution terms before bundling data.

**Acceptance gate:** hand-checked fixtures reproduce expected calculations; malformed or stale inputs are surfaced; every output links to its source and formula version; no trade execution or personalized advice is exposed.

## Remaining 20 product specifications

These are implementation briefs, not approval to create repositories. Every item must pass the same discovery, overlap, threat-model, and release-ownership gates as the first five.

| # | Product | MVP boundary and architecture | Minimum acceptance evidence |
|---|---|---|---|
| 06 | AgentForgeX3 | Typed agent manifests, capability registry, task scheduler, bounded runtime, tool gateway, cancellation and traceable handoffs. Audit Onyx3, Pulsex3, Vertex3, Cometx3, Blazex3, and Flux3 first. | Multi-agent fixture run demonstrates least privilege, denied capability, cancellation, deterministic handoff, and trace record. |
| 07 | EvalGuardX3 | Versioned JSONL datasets, pinned runner adapters, scoring and regression reports. Audit Vortex3 and Apex3 before implementation. | Repeated run on pinned fixtures yields deterministic report; configured regression gate fails on a known degraded fixture. |
| 08 | PromptVaultX3 | Strict prompt/config schemas, immutable versions, approval/publish/rollback flow, evaluation links, and access audit. | Any published version is reproducible; rollback preserves prior history; secret and unsafe-config fixtures are rejected. |
| 09 | MCPShieldX3 | Server registry and deny-by-default tool gateway with schema checks, identity, authorization, approval, timeout, output filtering, and audit. Extend or consolidate Matrix3/Complex3/Dynamox3 unless source audit establishes a distinct boundary. | Unapproved server/tool, invalid arguments, revoked grant, timeout, and unsafe output are rejected and logged. |
| 10 | ModelFleetX3 | Model inventory, provider health probes, deployment profiles, controlled rollout/rollback, and resource metadata. Audit Fusionx3/Helixx3/Prismx3 first. | Test endpoints show unhealthy detection, bounded routing, and rollback to a known prior profile. |
| 11 | DataSentinelX3 | Data contracts, schema/freshness checks, duplicates, lineage, and quality reports over local fixtures; keep PII out of telemetry. | Missing values, schema drift, duplicates, stale input, and valid data produce correctly classified reports. |
| 12 | FlowPilotX3 | Durable workflow DSL, persisted checkpoints, retries, replay, scheduling, and dead-letter state. Audit Forgex3 and Pulsex3; avoid duplicating AutoMantX3. | Worker restart resumes persisted work without duplicate side effects; failed tasks are replayable and auditable. |
| 13 | CloudKrakX3 | Read-only cloud inventory and policy evaluation, starting with Terraform/OpenTofu parsing and fixture evidence. Audit Falconx3/Beaconx3/Apex3. | Misconfiguration fixture is detected with resource, rule, evidence, and safe remediation guidance; no destructive action is offered. |
| 14 | SupplyLockX3 | Dependency inventory, SBOM/artifact digest binding, license/advisory policy inputs, and provenance verification. Audit Aurorax3 and Apollox3. | Tampered digest and missing required provenance fail closed; valid evidence is tied to exact artifact identity. |
| 15 | CodeProofX3 | Change identity, diff/test/CI evidence links, policy decisions, and signed report verification. Prefer Apollox3 as the implementation home unless an independent adopter needs a separate release. | Mismatched SHA, stale test run, missing required evidence, and invalid signature fail closed. |
| 16 | TraceNovaX3 | OpenTelemetry-compatible ingestion/correlation and service-level views; redact sensitive fields and apply bounded retention. Audit Apex3 and Echox3. | A fixture request links logs, metrics, and spans and surfaces an injected failure without leaking test secrets. |
| 17 | CostKrakX3 | Read-only billing/AI usage imports, allocation, budget thresholds, anomaly explanation, and scenario forecasts. | Imported sample reconciles to stated totals, records assumptions, and flags a known threshold breach. |
| 18 | APIForgeX3 | OpenAPI/schema validation, version compatibility, contract tests, mock responses, and reproducible reports. Audit Gatewayx3 and Dynamox3. | A breaking fixture is classified and reported; compatible fixture passes; output is stable across reruns. |
| 19 | DevPortalX3 | Service catalog, owners, templates, docs discovery, and evidence-backed CI/security scorecards. Audit Gatewayx3/Apex3 and use source-backed statuses only. | Template creates a sample project and portal status links to real workflow evidence; unknown status is not shown as healthy. |
| 20 | RecoverX3 | Backup inventory, isolated restore checks, checksums, measured recovery time, and documented objectives. | Test restore verifies content and records measured recovery time; backup existence alone never counts as success. |
| 21 | VisionKrakX3 | Safe image/video ingestion, preprocessing, pluggable inference, annotation, and fixed split evaluation. | Publish dataset split, hardware context, precision/recall/F1 and latency; malformed/oversized media is rejected. |
| 22 | MechNovaX3 | Offline sensor/process data ingestion, OEE, downtime, defect trends, and maintenance experiments. Keep OT integrations read-only and isolated. | Sample OEE calculations match hand-checked values and injected sensor/downtime anomalies are identified. |
| 23 | TwinForgeX3 | Entity/state model, deterministic simulator, scenario runner, time-series output, and visualization adapter. Keep production control outside the system. | Defined simulation is reproducible and predicted values are compared to an identified sample baseline. |
| 24 | GreenPulseX3 | Meter readings, unit normalization, versioned emissions factors, reporting periods, and provenance-aware scenarios. | Report can be recalculated from source readings and factor version, with assumptions and uncertainty visible. |
| 25 | LearnKrakX3 | Course/topic graph, authored question bank, deterministic grading, adaptive practice schedule, and learner progress. Use synthetic data until privacy/consent controls are reviewed. | Manually checked grading, prerequisites, source citations, and analytics pass; role/consent boundaries are tested. |

## Shared repository standard

Use the proposed Python-oriented structure only when it fits the product. Each approved project must have its own installation path, release, documentation, tests, threat model, and maintainer. Frontend, Rust, Go, data-science, and industrial projects should use native layouts rather than empty template directories.

Before a new repository is created, require:

- A named user, recurring problem, measurable outcome, and documented alternative/competitive review.
- A source-level overlap decision against the 41-repository inventory, with an explicit reuse/consolidate/new-repo rationale.
- Reviewed architecture, trust boundaries, threat model, and data classification.
- A working vertical slice and focused unit, integration, negative, regression, and security tests.
- Fail-closed CI, pinned third-party actions, least-privilege workflow permissions, dependency/secret scans, and artifact identity checks appropriate to the release.
- Evidence for every scorecard point. No score, benchmark, security claim, screenshot, or badge is awarded on intent alone.
- A maintainer, release/rollback procedure, support policy, license/attribution review, and documented maintenance budget.

## Execution gates and order

| Gate | Required output | Stop condition |
|---|---|---|
| 0 — Portfolio fit | Exact-name check, 41-repository source audit, product boundary, user, alternatives, and license/reuse decision. | Existing project already meets the need and no independent release boundary is evidenced. |
| 1 — Discovery | Problem interviews, current workaround, measurable success criterion, and counter-evidence. | No repeated problem or no user willing to test a prototype. |
| 2 — Architecture | Reviewed interfaces, threat model, data flow, deployment constraints, and test plan. | Unbounded permissions, unclear data rights, or no safe operational boundary. |
| 3 — Vertical slice | End-to-end use case with deterministic fixtures and negative tests. | A critical safety/security failure, or solution is only a generated demo. |
| 4 — Hardening | Reliability/resource limits, security regression suite, reproducible CI/build, and evidence bundle. | Missing required evidence or any fail-open path. |
| 5 — Release decision | Independent review, support owner, documented limitations, adoption evidence, and release/rollback plan. | No distinct user value, no maintainer, or no supportable operating cost. |

Run the five proposed flagships in the recommended order, but do not start the next implementation until the current project passes its discovery and overlap gates. Only after five decisions should the specialized 20 be ranked; do not assume all five flagships—or all 25 total—will pass.

## Portfolio interoperability

Use documented, versioned APIs or portable data formats where a real integration exists. Keep adapters optional, document identity and trust mapping, and test loss of the peer service. No circular dependencies and no hidden requirement to install another CruzX repository. Until integration tests exist, diagrams show intended relationships only.

## Scorecard and evidence rules

Use the 100-point categories from the proposal as a target rubric, not a marketing score. Award points only when evidence is independently repeatable and linked to the exact commit/artifact under review. Missing, stale, simulated, or mismatched evidence earns no verified points. A test count, README, badge, or generated report is not proof by itself.

## Draft artifact status

`drafts/cyberwolvx3/` is deliberately a domain-model review draft: it validates explicitly authorized asset scope and defines normalized asset/finding records. It does not scan networks, ingest live data, persist records, authenticate users, or claim production readiness. Treat it as a candidate starting point that can be discarded if discovery selects an existing repository instead.
