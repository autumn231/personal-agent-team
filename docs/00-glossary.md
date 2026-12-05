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
| Boss | The human who sets direction, approves decisions, and performs final acceptance. |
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
| Objection | A formal halt raised by the Executor when a Task Package is ambiguous, risks breaking existing behavior, or admits a significantly simpler approach. |
| No-Go Zone | A file, behavior, or settled decision that a Task Package or the spec prohibits changing. |
| Delivery Set | The items shipped together at a release, tiered by release size; see [D15](02-workflow-spec.md#d15-delivery). |
| Changelog | The per-release record of concrete changes, written in plain language against the actual diff. |
| Acceptance Checklist | The itemized list the Boss executes on a real device to accept or reject a release. |

## Quota and Verification

| Term | Definition |
|---|---|
| Quota Circuit Breaker | A predefined quota threshold that mandates a specific action (restrict, stop, summarize) when crossed; see [D4](02-workflow-spec.md#d4-quota-discipline). |
| Short Window | A quota window that refreshes within hours (e.g., a five-hour window). |
| Cycle Pool | A quota pool that refreshes on a fixed cycle (e.g., weekly). |
| Model Tier | Executor capability grades: three routine tiers — Tier-Low, Tier-Mid, Tier-High — plus Tier-XHigh, the tier above Tier-High, usable only when the Boss names it; see [D1](02-workflow-spec.md#d1-model-tiering). Current mapping: Current Product Mapping, below. |
| Tiered Verification | The rule that test scope scales with work stage: affected tests during development, the full suite at job wrap-up and before release; see [D6](02-workflow-spec.md#d6-tiered-verification). |
| Render Acceptance | Approval of a UI change based on previews rendered from real code before packaging; see [D8](02-workflow-spec.md#d8-rendering). |
| Smoke Round | One fixed round of automated testing on a Cloud Device Testing service; mandatory in the two cases of D12.1 — one full round before a major release, and for changes touching the native layer, permissions, or vendor-ROM behavior; see [D12](02-workflow-spec.md#d12-cloud-device-testing). |
| Metered Seat | A pay-per-use model seat (coding/rescue, review, consultation) called by API, outside the subscription pool; seats and their triggers are defined in [07 · Dual-Track Workflow](07-dual-track-workflow.md). |
| Routine Track | The default workflow track of [07](07-dual-track-workflow.md): metered seats stay off by default and engage only under named conditions. |
| Surge Track | The workflow track of [07](07-dual-track-workflow.md) for contests and hard problems: metered seats join the pipeline under a cost cap fixed at kickoff. |
| Cloud Device Testing | Automated testing on physical or virtual devices operated by an external platform (e.g., Firebase Test Lab). |

## Current Product Mapping — Executor Model Tiers

This section records the **current** product mapping for the abstract Model Tiers. It is a current mapping, not normative text: product names and effort levels change, and if a product is renamed or withdrawn, the abstract Tier names govern and this table is simply updated.

| Abstract tier | Current product mapping |
|---|---|
| Tier-Mid (the default; routine work runs here) | Antigravity Neon, Medium effort |
| Tier-High (complex batches; self-escalation under [D1](02-workflow-spec.md#d1-model-tiering)) | Antigravity Neon, High effort; heavy rework batches MAY use Antigravity Hydrogen, High effort |
| Tier-XHigh (the tier above Tier-High; named use only) | Antigravity Neon, Extra-High effort |
| Not for routine use | Antigravity Carbon family |

## Infrastructure and Rules

| Term | Definition |
|---|---|
| Build Machine | The core worker node that hosts the Executor, all builds, all signing material, and the 3D modeling front end. In the reference deployment it is called "the Work Machine". |
| Editing Node | A free-tier worker node dedicated to code-driven video rendering, keyframe stills, and compositing. It holds no credentials and connects only to the Manager Environment. In the reference deployment it is called "the Editing Zone". |
| Rendering Node | A free-tier worker node dedicated to headless 3D rendering. It holds no credentials and connects only to the Manager Environment. In the reference deployment it is called "the Rendering Zone". |
| Single-Copy Rule | Each artifact class keeps exactly one canonical copy across all nodes; other nodes hold per-job replicas only (see [A9.8](01-team-architecture.md#a9-environment-topology)). |
| Skill Parking | Low-frequency, specialized, or superseded Executor skills are moved out of the resident skill set into a parking directory whose manifest states each skill's reactivation trigger; the Manager restores a parked skill when a job needs it (see [D7.5](02-workflow-spec.md#d7-always-on-rules-budget)). |
| Manager Environment | The sandboxed environment bundled with the Manager, used for coordination and light work only. Builds and training MUST NOT run in the Manager Environment. In the reference deployment it is called "the Office". |
| Heavy Job | A CPU- or memory-intensive operation (build, rendering, long Executor task, training run) subject to the Mutual-Exclusion Lock. |
| Mutual-Exclusion Lock | The blocking lock that serializes Heavy Jobs on the Build Machine; see [scripts/heavy-lock.sh](../scripts/heavy-lock.sh). |
| Always-on Rules | The rule set loaded into every Session, capped at 2,000 tokens; see [D7](02-workflow-spec.md#d7-always-on-rules-budget). |
| On-Demand Rules | Rule files read only when relevant to the current task; detail rules MUST reside here, not in the Always-on Rules. |
| Credential Vault | The Manager-side secure store holding coordination-class credentials only; see [P3](05-platform-access-and-credentials.md#p3-storage-domains). |
| Build-Machine-Only Credential | A credential or key file that MUST be stored on the Build Machine and MUST NOT be copied to any other domain (sole exception: the encrypted disaster-recovery archive of [P3.5](05-platform-access-and-credentials.md#p3-storage-domains)); see [P3](05-platform-access-and-credentials.md#p3-storage-domains). |

## Cross-References

- [01 · Team Architecture](01-team-architecture.md)
- [02 · Development Workflow Spec](02-workflow-spec.md)
- [05 · Platform Access and Credentials](05-platform-access-and-credentials.md)
- [07 · Dual-Track Workflow](07-dual-track-workflow.md)
