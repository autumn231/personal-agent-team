<div align="center">

# personal-agent-team

**Purpose: a field-tested operating spec for a four-role team — one human, a coordinating agent, a coding agent, and platform services — that ships software under small-team control, on free-tier infrastructure.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Docs: English](https://img.shields.io/badge/Docs-English-green?style=flat-square)](docs/00-glossary.md)
[![README: 中文](https://img.shields.io/badge/README-%E4%B8%AD%E6%96%87-orange?style=flat-square)](README.md)

</div>

[中文版](README.md)

## Highlights

- **Lightweight.** Daily operation requires no local computer: the developer designs and continuously iterates this workflow, issuing tasks, making key decisions, and performing final acceptance from a phone; the Manager runs in the cloud sandbox bundled with the subscription; execution and builds run on a free-tier Worker Node. A computer owned by the adopter can also be connected to serve as the Build Machine role, adding an extra Worker Node.
- **Low cost.** The core cost is one mainstream AI subscription (the Executor is driven by Google AI Pro); build, compute, device testing, code hosting, and backup all run on platform free tiers. One exception: metered compute (e.g., Modal) requires a linked bank card even when only the free credit is used; where card linking is unacceptable, that slot can be filled by free-tier compute instead.
- **Pluggable capabilities.** Collaborators connect through capability interfaces; replacing a provider does not change the workflow itself — remote compute can be swapped between Kaggle and Colab, and likewise for hosting and device-testing platforms. Adding or removing a capability changes only the access configuration and credential placement, not the spec clauses.
- **Professional, not bloated.** The full discipline set is defined — Task Packages, Quota Circuit Breakers, Tiered Verification, release gates — but every clause is sized for small scale: solo developers and teams of two to five, with no heavy multi-agent framework and no dedicated operations role.

---

## What This System Is

Target adopters: solo developers and teams of two to five. The body documents are in English — their primary readers are agents; this page is the English guide. New readers should start with the [Quickstart](docs/90-quickstart.md): one full cycle in about two hours.

| Role | Filled By | Responsibilities |
|---|---|---|
| Developer (Workflow Designer) | A human | Designs and iterates role boundaries, Task Package contracts, and acceptance gates; sets architectural boundaries and direction; makes key decisions one item at a time; performs final acceptance on a real device |
| Manager | Muse | Decomposes work into Task Packages; reviews code; runs verification; produces render previews; relays artifacts between nodes; accepts media work by frame sampling and image review; schedules quota and pacing |
| Executor | Antigravity (agy) | Implements Task Packages and production scripts; runs builds and local self-checks; reports results with evidence; raises Objections |
| Collaborators | Platforms and services | External capacity on demand; the inventory is given in Currently Available Capabilities below |

The collaboration sequence is fixed: **Developer scopes & decides → Manager packages → Executor builds → Manager verifies → Developer accepts.** The role boundaries are the quality gate. Full definitions: [Team Architecture](docs/01-team-architecture.md).

```mermaid
flowchart TB
    B["Developer (Workflow Designer · human)"]
    subgraph ME["Office (Manager Environment · Hub)"]
        M["Manager · Muse"]
    end
    subgraph WN["Worker Nodes (one or more; capabilities may merge or split)"]
        E["Executor · Antigravity (build · signing)"]
        V["Video rendering · Keyframe stills · Compositing"]
        R["Blender headless rendering"]
    end
    C["Collaborators (platforms and services)"]
    B -->|"1 Scoping & key decisions"| M
    M -->|"2 Task Packages"| E
    E -->|"3 Results with evidence"| M
    M -->|"4 Verified delivery"| B
    M <-->|"Jobs and artifacts relayed"| V
    M <-->|"Models, scripts and renders relayed"| R
    C -.->|"Capacity on demand"| M
    C -.->|"Build and test capacity"| E
```

The system runs in a star topology: the Manager Environment is the sole hub, attached to one or more Worker Nodes that never connect to each other, and every cross-node transfer relays through the hub. Worker Nodes divide work by capability (Executor Sessions, builds, signing, video rendering, 3D rendering); one machine may carry several capabilities, or they may be split across machines — the deployment shape is freely composable, and the spec constrains capabilities and boundaries only. The minimum loop for software work is two environments: the Manager Environment and one Worker Node carrying the build capability.

- **Manager Environment.** The temporary sandbox bundled with the subscription: coordination, Task Package authoring, review, scheduling, and cross-node relay; the canonical store of raw media assets. Builds do not run here.
- **Worker Node.** Any machine that carries Heavy Work, one node and up. The Build Machine role (builds, signing, Executor Sessions, the 3D modeling front end, and long jobs) is the core capability set; a Worker Node keeps no raw media originals, and build caches own a dedicated persistent volume. See [Environment Topology](docs/01-team-architecture.md#a9-environment-topology).
- **Render capabilities (video / 3D).** Placed on a dedicated zero-credential node, or in an isolated boundary on a shared Worker Node; rendering has zero access to signing credentials, and media arrives only as ephemeral per-job copies, removed on job close.

Cost structure: the Manager and the Executor are subscription AI tools; everything else comes from platform free tiers, so the pipeline requires no expenditure beyond one mainstream AI subscription. The developer designs this workflow — defining role boundaries, gates, architecture, and acceptance criteria while retaining the core capability to build independently without AI; AI handles verifiable execution and review stages.

---

## Currently Available Capabilities

The authoritative inventory is [Collaborators](docs/01-team-architecture.md#a5-collaborators) and the [Access Inventory](docs/05-platform-access-and-credentials.md#p1-access-inventory); free-tier figures and expiry dates are maintained in one place only, the [Dependencies](docs/08-dependencies.md) table. This section summarizes status only.

### In Use

- **AI subscription tools.** The Manager (Muse) and the Executor (Antigravity) themselves, signed in with the subscription account.
- **Code hosting and CI.** GitHub: version control, collaboration, and continuous integration.
- **Remote compute.** Kaggle (GPU/TPU free tier for training and bulk jobs); Colab as a fallback access point, available and currently idle; Modal as metered compute, enabled on demand.
- **Cloud Device Testing.** Firebase Test Lab: pre-release Smoke Rounds on physical devices.
- **Hosting and backup.** EdgeOne Pages publishes web projects; Google Drive mirror-syncs the workspace on a schedule.
- **Render capabilities.** Video rendering, keyframe stills, and compositing, plus headless Blender rendering, attached on demand (dedicated node or isolated boundary on a shared node).
- **Platform services and retrieval.** Cloudflare (official documentation retrieval and API resource management); Parallel (web search, fetch, and typed decisions through the provider's hosted MCP; anonymous tier, no credential); URNetwork (proxy egress through a distributed network).
- **Content production.** NotebookLM: source-grounded notebooks. The API surface is partial; functions outside the API are performed in the web interface or not at all.
- **Notification channel.** An instant-messaging push service that delivers release and decision notices to the developer; the provider is not named.

Proven workflow-level capabilities: continuous iteration and release for real applications; parallel maintenance of multiple projects; orchestration of remote compute jobs; content and multimedia production collaboration (text, code-driven video, 3D modeling and rendering); unattended routine duty. Itemized definitions: [Proven Capabilities](docs/04-capabilities-and-extensions.md#proven-capabilities).

### Reserved, Not Enabled

- **Additional stack profiles, multiple Executors, role fission, deeper automation.** All are reserved extension paths and remain untested. See [Reserved Extension Paths](docs/04-capabilities-and-extensions.md#reserved-extension-paths).

---

## Core Mechanisms

- **Decisions first (D0).** For plan-level decisions, research is completed in full before an item is presented; items are presented one at a time.
- **Task Package contract (D3).** Every assignment carries a goal with acceptance criteria, definition points, reference points, affected tests, No-Go Zones, and commit requirements. The Executor is autonomous on the implementation path; red lines constrain outcomes.
- **Quota Circuit Breakers (D4).** Usage is read from the official source at three mandatory checkpoints — before work, at Session switches, at job wrap-up. At defined thresholds, work is restricted or stopped and a Status Summary is written.
- **Model Tiering (D1).** Tier-Mid is the flat default; the Executor self-escalates to Tier-High when stuck and notes it in its report. Tiers above Tier-High are used only when explicitly designated by the developer.
- **Tiered Verification & Multi-Model Cross-Review (D6).** Affected tests during development (plus dependents and smoke scope at routine job wrap-up); the full suite runs before release (or at release-shipping wrap-up) only. Acceptance cites a written Verification Record, never the Executor's self-report. High-stakes deliverables support cross-model blind review (D6.15): independent model family, no Executor self-review, target-bar calibration, evidence-backed advisory findings under quota/cost caps.
- **Skill-Suite Governance (D7.8).** Executor skills live as canonical domain suites in a parking store; before dispatch, the Manager scans the parking manifest and activates only the needed suite(s) (composable/stackable across domains), announces installs beforehand, and keeps Manager and Executor skill inventories strictly separated.
- **Render Acceptance (D8).** UI changes are rendered from real code and confirmed under a graded rule before packaging. Hand-drawn mockups are prohibited as previews.
- **Delivery (D15).** Large releases ship with an Acceptance Checklist executed on physical hardware. Merge and release are decoupled: merge follows Manager acceptance; real-device acceptance gates the formal release.

Full spec: [Development Workflow Spec](docs/02-workflow-spec.md). Android implementation layer: [Android Profile](docs/03-android-profile.md).

---

## Repository Layout

| Directory | Contents |
|---|---|
| `docs/` | The spec corpus: [Glossary](docs/00-glossary.md), [Team Architecture](docs/01-team-architecture.md), [Workflow Spec](docs/02-workflow-spec.md), [Android Profile](docs/03-android-profile.md), [Capabilities and Extensions](docs/04-capabilities-and-extensions.md), [Platform Access and Credentials](docs/05-platform-access-and-credentials.md), [Field Lessons](docs/06-field-lessons.md), [Dual-Track Workflow](docs/07-dual-track-workflow.md) (on-demand surge runbook), [Dependencies](docs/08-dependencies.md) (single source for quotas and expiry dates), [Worker Node Setup](docs/09-worker-node-setup.md) (generic Worker Node onboarding), [Quickstart](docs/90-quickstart.md) (first full cycle in about two hours); plus the [Agent Bootstrap](AGENT_BOOTSTRAP.md) and the [Changelog](CHANGELOG.md) at the repository root |
| `templates/` | [Task Package](templates/task-package.md), [Result Envelope](templates/result-envelope.md), [Session Handoff](templates/session-handoff.md), [Verification Record](templates/verification-record.md), [Always-on Rules](templates/always-on-rules.md), [Release Checklist](templates/release-checklist.md) |
| `checklists/` | [Rules Pruning](checklists/rules-pruning.md) |
| `scripts/` | [Reference Integrity Checker](scripts/check-references.py), [Dispatch & Envelope Validator](scripts/validate-dispatch.py), [Delivery Gate Validator](scripts/validate-delivery.py), [Heavy-Job Lock](scripts/heavy-lock.sh), [Gradle Dual Cache](scripts/gradle-dual-cache.md), [Cloud Device Smoke Round](scripts/testlab-smoke.sh), [Usage Snapshot Hook](scripts/usage-snapshot-hook.sh) |

---

## How to Adopt This Playbook

1. **Set up the two environments.** Use the subscription sandbox as the Manager Environment and one small cloud development machine as a Worker Node (a free tier suffices); builds, signing, and long jobs run only on Worker Nodes. The video and 3D render capabilities attach later, on demand (a dedicated node, or an isolated boundary on the same node). See [Environment Topology](docs/01-team-architecture.md#a9-environment-topology) and [Worker Node Setup](docs/09-worker-node-setup.md).
2. **Fix the four roles and the sequence.** The developer owns workflow design, scoping decisions, and final acceptance; the Manager packages and verifies; the Executor implements Task Packages; Collaborators connect on demand. See [Team Architecture](docs/01-team-architecture.md).
3. **Install three disciplines first.** The Task Package contract (D3), Quota Circuit Breakers (D4), and the Delivery discipline (D15) come first; the rest follows. See [Development Workflow Spec](docs/02-workflow-spec.md).
4. **Connect Collaborators on demand.** Code hosting and the notification channel first; compute, Cloud Device Testing, and backup one at a time as projects require, with each credential placed in its storage domain. See [Platform Access and Credentials](docs/05-platform-access-and-credentials.md).
5. **Run one small project end to end.** Validate the role split and the gates with one full release cycle (scope & decide → package → build → verify → accept) before scaling to parallel projects. See [Proven Capabilities](docs/04-capabilities-and-extensions.md#proven-capabilities).
6. **Gate every release.** Render previews for UI changes; run a cloud-device Smoke Round where [D12](docs/02-workflow-spec.md#d12-cloud-device-testing) makes it mandatory; for large releases, execute the Acceptance Checklist on physical hardware. See the [Release Checklist](templates/release-checklist.md) (which carries the Manager pre-package gate as its Section A).

---

## Scope and Disclosure

This lineup is tested with exactly one combination: Muse as Manager and Antigravity as Executor. Other agents are untested; drop-in substitution is not guaranteed. The tool-independent parts — the four-role split, the Task Package contract, Quota Circuit Breakers, Tiered Verification, Render Acceptance, real-device acceptance — are designed to transfer to other agents and stacks; substitution of the Executor changes tool configuration, not the method.

Free-tier figures in this playbook are orders of magnitude as of writing. Platform policies change; consult the official source for current values.

---

## Acknowledgments

Thanks to the standard-protocol metered API providers and free-tier platform services that allow this workflow to extend capacity on demand at low cost.

---

## License

MIT — see [LICENSE](LICENSE).
