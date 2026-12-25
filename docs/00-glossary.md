---
id: glossary
scope: Terminology for the entire playbook
status: proven
---

# Glossary

## Scope

This glossary is the single source of truth for playbook terminology. Each core concept has exactly one standard English term. Normative documents MUST use the standard term in full throughout; only generic industry abbreviations (CI, UI, API, GPU) MAY be shortened. Documents link to the relevant anchor at first use instead of redefining the term.

## Roles

| Term | Definition |
|---|---|
| Developer | The human developer and workflow designer who architects and iterates the pipeline boundaries, retains independent development capability, sets scope and technical direction, makes key decisions, and performs final acceptance. |
| Manager | The coordinating agent (e.g., Muse). The Manager decomposes work into Task Packages, reviews output, runs verification, schedules quota, and relays artifacts between nodes. For media work, acceptance is visual (frame sampling and image review). The Manager MUST NOT write code in the Executor's place. |
| Executor | The coding agent (e.g., Antigravity). The Executor implements Task Packages, runs builds, and reports results with evidence. The remit includes video and 3D production code; handoff requires local deterministic self-checks (see [D6.3](02-workflow-spec.md#d6-tiered-verification)). |
| Collaborator | An external platform or service that supplies a defined capability (compute, hosting, testing, notification, backup, content production) under a defined free-tier limit. |

## Work Units and Artifacts

| Term | Definition |
|---|---|
| Task Package | The sole unit of assignment from Manager to Executor. Two tiers exist: Lite (three parts) and Full (six parts); see [D3](02-workflow-spec.md#d3-task-package-contract). Package tiers are a separate dimension from Model Tiers. |
| Session | One continuous working conversation between the Manager and the Executor for one job. |
| Session Handoff | The structured summary that transfers state from a closing Session to its successor; see [templates/session-handoff.md](../templates/session-handoff.md). |
| Status Summary | The written record produced when work stops at a Quota Circuit Breaker or at a Session boundary: completed work, key decisions, open questions. |
| Objection | A formal halt raised by the Executor against a Task Package under the trigger conditions of [A4.4](01-team-architecture.md#a4-executor). |
| No-Go Zone | A file, behavior, or settled decision that a Task Package or the spec prohibits changing. |
| Delivery Set | The items shipped together at a release, tiered by release size; see [D15](02-workflow-spec.md#d15-delivery). |
| Changelog | The per-release record of concrete changes, written in plain language against the actual diff. |
| Acceptance Checklist | The itemized list the Developer executes on a real device to accept or reject a release. |

## Quota and Verification

| Term | Definition |
|---|---|
| Quota Circuit Breaker | A predefined quota threshold that mandates a specific action (restrict, stop, summarize) when crossed; see [D4](02-workflow-spec.md#d4-quota-discipline). |
| Short Window | A quota window that refreshes within hours (e.g., a five-hour window). |
| Cycle Pool | A quota pool that refreshes on a fixed cycle (e.g., weekly). |
| Model Tier | Abstract Executor capability grades (Tier-Low, Tier-Mid, Tier-High, Tier-XHigh); assignment and escalation rules are defined in [D1](02-workflow-spec.md#d1-model-tiering) (current mapping: [08 Dependencies](08-dependencies.md#current-product-mapping--executor-model-tiers)). |
| Tiered Verification | The rule that test scope scales with work stage; stage-by-stage scope is defined in [D6](02-workflow-spec.md#d6-tiered-verification). |
| Render Acceptance | Approval of a UI change based on previews rendered from real code before packaging; see [D8](02-workflow-spec.md#d8-rendering). |
| Smoke Round | One fixed round of automated testing on a Cloud Device Testing service; triggers and substitution rules are defined in [D12](02-workflow-spec.md#d12-cloud-device-testing). |
| Metered Seat | A pay-per-use model seat (coding/rescue, review, consultation) called by API, outside the subscription pool; seats and their triggers are defined in [07 · Dual-Track Workflow](07-dual-track-workflow.md). |
| Routine Track | The default workflow track of [07](07-dual-track-workflow.md): metered seats stay off by default and engage only under named conditions. |
| Surge Track | The workflow track of [07](07-dual-track-workflow.md) for contests and hard problems: metered seats join the pipeline under a cost cap fixed at kickoff. |
| Cloud Device Testing | Automated testing on physical or virtual devices operated by an external platform (e.g., Firebase Test Lab). |
| Multi-Model Cross-Review | Blind peer review of high-stakes specifications, implementations, or deliverables by an independent model family separate from the producing Executor; review findings are advisory, calibrated to the target bar, evidence-backed, and quota/cost-capped (see [D6.15](02-workflow-spec.md#d6-tiered-verification)). |

## Current Product Mapping — Executor Model Tiers

The current product mapping for the abstract Model Tiers is maintained in [08 Dependencies](08-dependencies.md#current-product-mapping--executor-model-tiers), alongside the other current selections. The abstract Tier names are defined in [D1](02-workflow-spec.md#d1-model-tiering) and govern if a product is renamed or withdrawn.

## Infrastructure and Rules

| Term | Definition |
|---|---|
| Worker Node | Any environment attached to the Manager Environment that executes Heavy Jobs. A Worker Node declares capability tags (`executor`, `build`, `signing`, `video-render`, `3d-render`, `compute-relay`); a deployment may consolidate all capabilities onto one node or spread them across several, subject to the isolation rules of [A9.8](01-team-architecture.md#a9-environment-topology) and [P3](05-platform-access-and-credentials.md#p3-storage-domains). |
| Build Machine | The Worker Node role carrying the `executor`, `build`, and `signing` capabilities: it hosts the Executor, all builds, all signing material, and the 3D modeling front end. |
| Editing Node | The `video-render` capability role: code-driven video rendering, keyframe stills, and compositing. It may be placed on a dedicated node or in an isolated boundary on a shared Worker Node; in either form it executes with zero access to the signing credential domain (see [A9.8](01-team-architecture.md#a9-environment-topology)). |
| Rendering Node | The `3d-render` capability role: headless 3D rendering. It may be placed on a dedicated node or in an isolated boundary on a shared Worker Node; in either form it executes with zero access to the signing credential domain (see [A9.8](01-team-architecture.md#a9-environment-topology)). |
| Single-Copy Rule | Each artifact class keeps exactly one canonical copy across all nodes; other nodes hold per-job replicas only (see [A9.8](01-team-architecture.md#a9-environment-topology)). |
| Skill Parking | Moving non-resident Executor skills out of the active set into a canonical parking store indexed by a reactivation manifest; criteria and per-job composable suite activation are defined in [D7.5](02-workflow-spec.md#d7-always-on-rules-budget) and [D7.8](02-workflow-spec.md#d7-always-on-rules-budget). |
| Skill Suite | A named domain group of Executor skills (e.g., web, app, video, infra) stored in the parking store and activated on demand — singly or stacked in combination — before job dispatch, strictly separated from the Manager's coordination skill inventory (see [D7.8](02-workflow-spec.md#d7-always-on-rules-budget)). |
| Manager Environment | The sandboxed environment bundled with the Manager, used for coordination and light work only. Builds and training MUST NOT run in the Manager Environment. |
| Heavy Job | A CPU- or memory-intensive operation (build, rendering, long Executor task, training run) subject to the Mutual-Exclusion Lock. |
| Mutual-Exclusion Lock | The blocking lock that serializes Heavy Jobs on a Worker Node; see [scripts/heavy-lock.sh](../scripts/heavy-lock.sh). |
| Always-on Rules | The rule set loaded into every Session, capped at 2,000 tokens; see [D7](02-workflow-spec.md#d7-always-on-rules-budget). |
| On-Demand Rules | Rule files read only when relevant to the current task; detail rules MUST reside here, not in the Always-on Rules. |
| Credential Vault | The Manager-side secure store holding coordination-class credentials only; see [P3](05-platform-access-and-credentials.md#p3-storage-domains). |
| Build-Machine-Only Credential | A credential or key file restricted to the worker-side execution/signing storage domain; scope and exceptions are defined in [P3](05-platform-access-and-credentials.md#p3-storage-domains). |

## Cross-References

- [01 · Team Architecture](01-team-architecture.md)
- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)
- [07 · Dual-Track Workflow](07-dual-track-workflow.md)
- [09 · Worker Node Setup](09-worker-node-setup.md)
