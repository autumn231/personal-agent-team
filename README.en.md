<div align="center">

# personal-agent-team

**Purpose: a field-tested operating spec for a four-role team — one human, a coordinating agent, a coding agent, and platform services — that ships software under small-team control, on free-tier infrastructure.**

[![License: MIT](https://img.shields.io/badge/License-MIT-blue?style=flat-square)](LICENSE)
[![Docs: English](https://img.shields.io/badge/Docs-English-green?style=flat-square)](docs/00-glossary.md)
[![README: 中文](https://img.shields.io/badge/README-%E4%B8%AD%E6%96%87-orange?style=flat-square)](README.md)

</div>

[中文版](README.md)

## Highlights

- **Lightweight.** Daily operation requires no local computer: the Boss issues decisions and performs final acceptance from a phone; the Manager runs in the cloud sandbox bundled with the subscription; execution and builds run on a free-tier cloud Build Machine. A computer owned by the adopter can also be connected to serve as the Build Machine, adding a node of your own.
- **Low cost.** The core cost is one mainstream AI subscription (the Executor is driven by Google AI Pro); build, compute, device testing, code hosting, and backup all run on platform free tiers. One exception: metered compute (e.g., Modal) requires a linked bank card even when only the free credit is used; where card linking is unacceptable, that slot can be filled by free-tier compute instead.
- **Pluggable capabilities.** Collaborators connect through capability interfaces; replacing a provider does not change the workflow itself — remote compute can be swapped between Kaggle and Colab, and likewise for hosting and device-testing platforms. Adding or removing a capability changes only the access configuration and credential placement, not the spec clauses.
- **Professional, not bloated.** The full discipline set is defined — Task Packages, Quota Circuit Breakers, Tiered Verification, release gates — but every clause is sized for small scale: solo developers and teams of two to five, with no heavy multi-agent framework and no dedicated operations role.

## Contents

- [Highlights](#highlights)
- [What This System Is](#what-this-system-is)
- [Currently Available Capabilities](#currently-available-capabilities)
- [Core Mechanisms](#core-mechanisms)
- [Repository Layout](#repository-layout)
- [How to Adopt This Playbook](#how-to-adopt-this-playbook)
- [Scope and Disclosure](#scope-and-disclosure)
- [Acknowledgments](#acknowledgments)
- [License](#license)

---

## What This System Is

Target adopters: solo developers and teams of two to five. The body documents are in English — their primary readers are agents; this page is the English guide. New readers should start with the [Quickstart](docs/90-quickstart.md): one full cycle in about two hours.

| Role | Filled By | Responsibilities |
|---|---|---|
| Boss | A human | Sets direction; approves decisions one item at a time; performs final acceptance on a real device |
| Manager | Muse | Decomposes work into Task Packages; reviews code; runs verification; produces render previews; relays artifacts between nodes; accepts media work by frame sampling and image review; schedules quota and pacing |
| Executor | Antigravity (agy) | Implements Task Packages and production scripts; runs builds and local self-checks; reports results with evidence; raises Objections |
| Collaborators | Platforms and services | External capacity on demand; the inventory is given in Currently Available Capabilities below |

The collaboration sequence is fixed: **Boss decides → Manager packages → Executor builds → Manager verifies → Boss accepts.** The Manager does not write code in the Executor's place; the Executor does not ship past the Manager; the Boss does not modify implementation details. The role boundaries are the quality gate. Full definitions: [Team Architecture](docs/01-team-architecture.md).

```mermaid
flowchart TB
    B["Boss (human)"]
    subgraph ME["Office (Manager Environment · Hub)"]
        M["Manager · Muse"]
    end
    subgraph BM["Work Machine (Build Machine)"]
        E["Executor · Antigravity"]
    end
    subgraph EN["Editing Zone (video node)"]
        V["Video rendering · Keyframe stills · Compositing"]
    end
    subgraph RN["Rendering Zone (3D node)"]
        R["Blender headless rendering"]
    end
    C["Collaborators (platforms and services)"]
    B -->|"1 Direction and one-at-a-time decisions"| M
    M -->|"2 Task Packages"| E
    E -->|"3 Results with evidence"| M
    M -->|"4 Verified delivery"| B
    M <-->|"Jobs and artifacts relayed"| V
    M <-->|"Models, scripts and renders relayed"| R
    C -.->|"Capacity on demand"| M
    C -.->|"Build and test capacity"| E
```

The system runs on four environments in a star topology: the Manager Environment is the sole hub, the three worker nodes never connect to each other, and every cross-node transfer relays through the hub.

- **Manager Environment** (called "the Office" in the reference deployment). It is the temporary sandbox bundled with the subscription. It hosts coordination, Task Package authoring, review, scheduling, and cross-node relay, and it is the canonical store of raw media assets; builds do not run here.
- **Build Machine** (called "the Work Machine" in the reference deployment). A free-tier cloud development machine that hosts builds, signing, Executor Sessions, the 3D modeling front end, and long jobs. The reference deployment is one free-tier InstaBox instance with 4 vCPUs and 8 GB of RAM, as of writing. It carries no video rendering toolchain and no raw media originals; its disk is reserved for builds. See [Environment Topology](docs/01-team-architecture.md#a9-environment-topology).
- **Editing Node** (called "the Editing Zone" in the reference deployment). A free-tier sandbox server that renders code-driven video, produces keyframe stills, and composites final media. It holds no credentials.
- **Rendering Node** (called "the Rendering Zone" in the reference deployment). A free-tier container that runs headless Blender rendering — lighting, materials, and camera work. It holds no credentials.

The minimum loop for software work remains two environments — the Manager Environment and the Build Machine. The Editing and Rendering Nodes are free-tier specialist spokes attached on demand for video and 3D pipelines; they add no cost.

Cost structure: the Manager and the Executor are subscription AI tools; build, compute, device testing, code hosting, and backup capacity come from platform free tiers. The pipeline requires no expenditure beyond one mainstream AI subscription. The human's part is exactly two duties: decisions and final acceptance.

---

## Currently Available Capabilities

The authoritative inventory is [Collaborators](docs/01-team-architecture.md#a5-collaborators) and the [Access Inventory](docs/05-platform-access-and-credentials.md#p1-access-inventory); free-tier figures and expiry dates are maintained in one place only, the [Dependencies](docs/08-dependencies.md) table. This section summarizes status only; quota figures are not repeated here.

### In Use

- **AI subscription tools.** The Manager (Muse) and the Executor (Antigravity) themselves, signed in with the subscription account.
- **Code hosting and CI.** GitHub: version control, collaboration, and continuous integration.
- **Remote compute.** Kaggle: the GPU/TPU free tier carries training and bulk jobs.
- **Remote compute (fallback).** Colab: a fallback access point for GPU notebook sessions; available, currently idle.
- **Metered compute.** Modal: pay-as-you-go compute capacity, enabled on demand.
- **Cloud Device Testing.** Firebase Test Lab: pre-release Smoke Rounds on physical devices.
- **Edge hosting.** EdgeOne Pages: publishing of web projects.
- **Cloud storage backup.** Google Drive: scheduled mirror sync of the workspace.
- **Video rendering node.** The Editing Zone: a free-tier sandbox server that renders code-driven video, produces keyframe stills, and composites final media; attached on demand.
- **3D rendering node.** The Rendering Zone: a free-tier container that runs headless Blender rendering; attached on demand.
- **Notification channel.** An instant-messaging push service that delivers delivery and decision notices to the Boss; the provider is not named.
- **Platform services and documentation.** Cloudflare: official documentation retrieval and platform resource management through the API.
- **Content production.** NotebookLM: source-grounded notebooks. The API surface is partial; functions outside the API are performed in the web interface or not at all.
- **Web retrieval.** Parallel: search, page fetch, and typed decisions through the provider's hosted MCP server; anonymous tier, no credential.
- **Network egress.** URNetwork: proxy egress through a distributed network.

Proven workflow-level capabilities: continuous iteration and release for real applications; parallel maintenance of multiple projects; orchestration of remote compute jobs; content and multimedia production collaboration (text, code-driven video, 3D modeling and rendering); unattended routine duty. Itemized definitions: [Proven Capabilities](docs/04-capabilities-and-extensions.md#proven-capabilities).

### Reserved, Not Enabled

- **Additional stack profiles, multiple Executors, role fission, deeper automation.** All are reserved extension paths and remain untested. See [Reserved Extension Paths](docs/04-capabilities-and-extensions.md#reserved-extension-paths).

---

## Core Mechanisms

- **Decisions first (D0).** For plan-level decisions, research is completed in full before a decision item is presented; items are presented one at a time.
- **Task Package contract (D3).** Every assignment carries a goal with acceptance criteria, definition points, reference points, affected tests, No-Go Zones, and commit requirements. The Executor is autonomous on the implementation path; red lines constrain outcomes.
- **Quota Circuit Breakers (D4).** Usage is read from the official source at three mandatory checkpoints — before work, at Session switches, at job wrap-up. At defined thresholds, work is restricted or stopped and a Status Summary is written.
- **Model Tiering (D1).** Tier-Mid is the flat default; the Executor self-escalates to Tier-High when stuck and notes the escalation in its report. Tiers above Tier-High are used only when the Boss names them.
- **Tiered Verification (D6).** Affected tests during development; the full suite at job wrap-up and before release only. Acceptance cites a written Verification Record, never the Executor's self-report.
- **Render Acceptance (D8).** UI changes are rendered from real code and confirmed under a graded rule before packaging. Hand-drawn mockups are prohibited as previews.
- **Delivery (D15).** Large releases ship with an Acceptance Checklist executed on physical hardware. Merge and release are decoupled: merge follows Manager acceptance; real-device acceptance gates the formal release.

Full spec: [Development Workflow Spec](docs/02-workflow-spec.md). Android implementation layer: [Android Profile](docs/03-android-profile.md).

---

## Repository Layout

| Directory | Contents |
|---|---|
| `docs/` | [Glossary](docs/00-glossary.md), [Team Architecture](docs/01-team-architecture.md), [Workflow Spec](docs/02-workflow-spec.md), [Android Profile](docs/03-android-profile.md), [Capabilities and Extensions](docs/04-capabilities-and-extensions.md), [Platform Access and Credentials](docs/05-platform-access-and-credentials.md), [Field Lessons](docs/06-field-lessons.md), [Dual-Track Workflow](docs/07-dual-track-workflow.md) (seats and cost models), [Dependencies](docs/08-dependencies.md) (single source for quotas and expiry dates), [Quickstart](docs/90-quickstart.md) (first full cycle in about two hours); plus the [Changelog](CHANGELOG.md) and the [Cross-Reference Index](index.md) (look up a clause's definition and its citations) at the repository root |
| `templates/` | [Task Package](templates/task-package.md), [Session Handoff](templates/session-handoff.md), [Verification Record](templates/verification-record.md), [Always-on Rules](templates/always-on-rules.md), [Release Checklist](templates/release-checklist.md) |
| `checklists/` | [Quota Circuit Breaker](checklists/quota-circuit-breaker.md), [Release Gate](checklists/release-gate.md), [Rules Pruning](checklists/rules-pruning.md) |
| `scripts/` | [Heavy-Job Lock](scripts/heavy-lock.sh), [Gradle Dual Cache](scripts/gradle-dual-cache.md), [Cloud Device Smoke Round](scripts/testlab-smoke.sh), [Usage Snapshot Hook](scripts/usage-snapshot-hook.sh) |

---

## How to Adopt This Playbook

1. **Set up the two environments.** Use the subscription sandbox as the Manager Environment and set up one small cloud development machine as the Build Machine (a free tier suffices); builds, signing, and long jobs run only on the Build Machine. The video and 3D specialist nodes attach later, on demand; they are not needed to start. See [Environment Topology](docs/01-team-architecture.md#a9-environment-topology).
2. **Fix the four roles and the sequence.** The Boss only decides and accepts; the Manager only packages and verifies; the Executor only implements Task Packages; Collaborators connect on demand. See [Team Architecture](docs/01-team-architecture.md).
3. **Install three disciplines first.** The Task Package contract (D3), Quota Circuit Breakers (D4), and the Delivery discipline (D15) come first; the remaining mechanisms follow. See [Development Workflow Spec](docs/02-workflow-spec.md).
4. **Connect Collaborators on demand.** Code hosting and the notification channel first; compute, Cloud Device Testing, and backup one at a time as projects require, with each credential placed in its storage domain. See [Platform Access and Credentials](docs/05-platform-access-and-credentials.md).
5. **Run one small project end to end.** Validate the role split and the gates with one full release cycle (decide → package → build → verify → accept) before scaling to parallel projects. See [Proven Capabilities](docs/04-capabilities-and-extensions.md#proven-capabilities). The [Quickstart](docs/90-quickstart.md) walks this first cycle end to end.
6. **Gate every release.** Render previews for UI changes; run a cloud-device Smoke Round where [D12](docs/02-workflow-spec.md#d12-cloud-device-testing) makes it mandatory; for large releases, execute the Acceptance Checklist on physical hardware. See [Release Gate](checklists/release-gate.md).

---

## Scope and Disclosure

This lineup is tested with exactly one combination: Muse as Manager and Antigravity as Executor. Other agents are untested; drop-in substitution is not guaranteed. The tool-independent parts — the four-role split, the Task Package contract, Quota Circuit Breakers, Tiered Verification, Render Acceptance, real-device acceptance — are designed to transfer to other agents and stacks; substitution of the Executor changes tool configuration, not the method.

Free-tier figures in this playbook are orders of magnitude as of writing. Platform policies change; consult the official source for current values.

---

## Acknowledgments

Thanks to Haoyong API (hhyapi.cc) for providing the model services behind this workflow's metered seats.

---

## License

MIT — see [LICENSE](LICENSE).
